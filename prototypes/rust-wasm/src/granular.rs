//! Granular synthesis engine
//!
//! This module implements a granular synthesizer that can be controlled
//! by a Letta agent for creative exploration.

use wasm_bindgen::prelude::*;
use std::f32::consts::PI;

/// Grain envelope type
#[wasm_bindgen]
#[derive(Clone, Copy)]
pub enum GrainEnvelope {
    Hann,      // Smooth, general purpose
    Triangle,  // Sharper attack/release
    Gaussian,  // Very smooth
}

/// A single grain of sound
struct Grain {
    position: usize,      // Position in source buffer
    size: usize,          // Size in samples
    age: usize,           // Current sample in grain
    pitch_ratio: f32,     // Playback speed
    amplitude: f32,       // Grain volume
    envelope: GrainEnvelope,
    active: bool,
}

impl Grain {
    fn new(position: usize, size: usize, pitch: f32, amp: f32, env: GrainEnvelope) -> Self {
        Grain {
            position,
            size,
            age: 0,
            pitch_ratio: pitch,
            amplitude: amp,
            envelope: env,
            active: true,
        }
    }

    /// Get the envelope value for the current age
    fn envelope_value(&self) -> f32 {
        let phase = self.age as f32 / self.size as f32;

        match self.envelope {
            GrainEnvelope::Hann => {
                0.5 * (1.0 - (2.0 * PI * phase).cos())
            }
            GrainEnvelope::Triangle => {
                if phase < 0.5 {
                    2.0 * phase
                } else {
                    2.0 * (1.0 - phase)
                }
            }
            GrainEnvelope::Gaussian => {
                // Simplified Gaussian
                let x = (phase - 0.5) * 6.0;  // -3 to 3
                (-x * x).exp()
            }
        }
    }

    /// Process one sample
    fn process(&mut self, source_buffer: &[f32]) -> f32 {
        if !self.active || self.age >= self.size {
            self.active = false;
            return 0.0;
        }

        // Calculate read position with pitch shifting
        let read_pos = self.position + (self.age as f32 * self.pitch_ratio) as usize;

        // Wrap or bounds check
        let sample = if read_pos < source_buffer.len() {
            source_buffer[read_pos]
        } else {
            0.0
        };

        // Apply envelope
        let output = sample * self.envelope_value() * self.amplitude;

        self.age += 1;

        output
    }
}

/// Granular synthesizer with Letta-friendly parameter interface
#[wasm_bindgen]
pub struct GranularSynth {
    sample_rate: f32,
    grain_size_ms: f32,           // Grain size in milliseconds
    grain_density: f32,            // Grains per second
    pitch_variation: f32,          // 0.0 to 1.0, amount of random pitch shift
    position_jitter: f32,          // 0.0 to 1.0, randomness in grain position
    amplitude: f32,                // Overall volume
    envelope_type: GrainEnvelope,

    // Internal state
    source_buffer: Vec<f32>,
    active_grains: Vec<Grain>,
    samples_since_grain: f32,
    playhead: usize,
}

#[wasm_bindgen]
impl GranularSynth {
    #[wasm_bindgen(constructor)]
    pub fn new(sample_rate: f32) -> GranularSynth {
        GranularSynth {
            sample_rate,
            grain_size_ms: 100.0,
            grain_density: 10.0,
            pitch_variation: 0.1,
            position_jitter: 0.1,
            amplitude: 0.5,
            envelope_type: GrainEnvelope::Hann,
            source_buffer: Vec::new(),
            active_grains: Vec::with_capacity(64),
            samples_since_grain: 0.0,
            playhead: 0,
        }
    }

    /// Set the source audio buffer
    pub fn set_source_buffer(&mut self, buffer: Vec<f32>) {
        self.source_buffer = buffer;
        self.playhead = 0;
    }

    /// Set grain size in milliseconds (Letta-adjustable parameter)
    pub fn set_grain_size(&mut self, size_ms: f32) {
        self.grain_size_ms = size_ms.clamp(1.0, 1000.0);
    }

    /// Set grain density in grains/second (Letta-adjustable parameter)
    pub fn set_density(&mut self, density: f32) {
        self.grain_density = density.clamp(0.1, 100.0);
    }

    /// Set pitch variation 0.0-1.0 (Letta-adjustable parameter)
    pub fn set_pitch_variation(&mut self, variation: f32) {
        self.pitch_variation = variation.clamp(0.0, 1.0);
    }

    /// Set position jitter 0.0-1.0 (Letta-adjustable parameter)
    pub fn set_position_jitter(&mut self, jitter: f32) {
        self.position_jitter = jitter.clamp(0.0, 1.0);
    }

    /// Set overall amplitude (Letta-adjustable parameter)
    pub fn set_amplitude(&mut self, amp: f32) {
        self.amplitude = amp.clamp(0.0, 1.0);
    }

    /// Set grain envelope type
    pub fn set_envelope(&mut self, envelope: GrainEnvelope) {
        self.envelope_type = envelope;
    }

    /// Get current parameters as JSON (for Letta agent)
    pub fn get_parameters_json(&self) -> String {
        format!(
            r#"{{
                "grain_size_ms": {},
                "grain_density": {},
                "pitch_variation": {},
                "position_jitter": {},
                "amplitude": {}
            }}"#,
            self.grain_size_ms,
            self.grain_density,
            self.pitch_variation,
            self.position_jitter,
            self.amplitude
        )
    }

    /// Process audio (fill output buffer)
    pub fn process(&mut self, output: &mut [f32]) {
        if self.source_buffer.is_empty() {
            // No source, output silence
            for sample in output.iter_mut() {
                *sample = 0.0;
            }
            return;
        }

        let samples_per_grain = self.sample_rate / self.grain_density;

        for sample in output.iter_mut() {
            // Should we spawn a new grain?
            if self.samples_since_grain >= samples_per_grain {
                self.spawn_grain();
                self.samples_since_grain = 0.0;
            }

            // Sum all active grains
            let mut output_sample = 0.0;
            for grain in &mut self.active_grains {
                if grain.active {
                    output_sample += grain.process(&self.source_buffer);
                }
            }

            // Remove inactive grains
            self.active_grains.retain(|g| g.active);

            *sample = output_sample * self.amplitude;

            self.samples_since_grain += 1.0;
            self.playhead += 1;

            // Wrap playhead
            if self.playhead >= self.source_buffer.len() {
                self.playhead = 0;
            }
        }
    }

    /// Spawn a new grain
    fn spawn_grain(&mut self) {
        if self.source_buffer.is_empty() {
            return;
        }

        let grain_size_samples = (self.grain_size_ms * self.sample_rate / 1000.0) as usize;

        // Random position jitter
        let jitter_range = (self.source_buffer.len() as f32 * self.position_jitter) as usize;
        let jitter = (js_sys::Math::random() * jitter_range as f64) as usize;
        let position = (self.playhead + jitter) % self.source_buffer.len();

        // Random pitch variation
        let pitch_range = 2.0f32.powf(self.pitch_variation) - 1.0;
        let pitch_offset = (js_sys::Math::random() as f32 - 0.5) * 2.0 * pitch_range;
        let pitch_ratio = 1.0 + pitch_offset;

        let grain = Grain::new(
            position,
            grain_size_samples,
            pitch_ratio,
            1.0,
            self.envelope_type,
        );

        self.active_grains.push(grain);
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_granular_synth_creates() {
        let synth = GranularSynth::new(44100.0);
        assert_eq!(synth.sample_rate, 44100.0);
    }

    #[test]
    fn test_grain_envelope() {
        let grain = Grain::new(0, 100, 1.0, 1.0, GrainEnvelope::Hann);
        let env = grain.envelope_value();
        assert!(env >= 0.0 && env <= 1.0);
    }
}
