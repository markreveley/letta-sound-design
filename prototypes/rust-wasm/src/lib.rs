//! Letta-WASM Audio: High-performance audio DSP for the browser
//!
//! This library provides WebAssembly-compiled audio processing algorithms
//! designed to work with Letta agents for intelligent parameter exploration.

use wasm_bindgen::prelude::*;
use std::f32::consts::PI;

mod granular;
mod utils;

pub use granular::GranularSynth;
pub use utils::*;

/// Initialize the WASM module
#[wasm_bindgen(start)]
pub fn init() {
    // Set up panic hook for better error messages
    #[cfg(feature = "console_error_panic_hook")]
    console_error_panic_hook::set_once();

    log("Letta-WASM Audio initialized!");
}

/// Simple oscillator for testing
#[wasm_bindgen]
pub struct Oscillator {
    sample_rate: f32,
    frequency: f32,
    phase: f32,
    waveform: Waveform,
}

#[wasm_bindgen]
#[derive(Clone, Copy)]
pub enum Waveform {
    Sine,
    Saw,
    Square,
    Triangle,
}

#[wasm_bindgen]
impl Oscillator {
    #[wasm_bindgen(constructor)]
    pub fn new(sample_rate: f32) -> Oscillator {
        Oscillator {
            sample_rate,
            frequency: 440.0,
            phase: 0.0,
            waveform: Waveform::Sine,
        }
    }

    pub fn set_frequency(&mut self, freq: f32) {
        self.frequency = freq.clamp(20.0, 20000.0);
    }

    pub fn set_waveform(&mut self, waveform: Waveform) {
        self.waveform = waveform;
    }

    pub fn process(&mut self, buffer: &mut [f32]) {
        let phase_increment = self.frequency / self.sample_rate;

        for sample in buffer.iter_mut() {
            *sample = match self.waveform {
                Waveform::Sine => (self.phase * 2.0 * PI).sin(),
                Waveform::Saw => 2.0 * self.phase - 1.0,
                Waveform::Square => if self.phase < 0.5 { 1.0 } else { -1.0 },
                Waveform::Triangle => {
                    if self.phase < 0.5 {
                        4.0 * self.phase - 1.0
                    } else {
                        3.0 - 4.0 * self.phase
                    }
                }
            };

            self.phase += phase_increment;
            if self.phase >= 1.0 {
                self.phase -= 1.0;
            }
        }
    }
}

/// Simple low-pass filter
#[wasm_bindgen]
pub struct LowPassFilter {
    cutoff: f32,
    resonance: f32,
    sample_rate: f32,
    // State variables
    y1: f32,
    y2: f32,
    x1: f32,
    x2: f32,
}

#[wasm_bindgen]
impl LowPassFilter {
    #[wasm_bindgen(constructor)]
    pub fn new(sample_rate: f32) -> LowPassFilter {
        LowPassFilter {
            cutoff: 1000.0,
            resonance: 0.7,
            sample_rate,
            y1: 0.0,
            y2: 0.0,
            x1: 0.0,
            x2: 0.0,
        }
    }

    pub fn set_cutoff(&mut self, cutoff: f32) {
        self.cutoff = cutoff.clamp(20.0, self.sample_rate * 0.5);
    }

    pub fn set_resonance(&mut self, resonance: f32) {
        self.resonance = resonance.clamp(0.0, 1.0);
    }

    pub fn process(&mut self, buffer: &mut [f32]) {
        // Simple 2-pole resonant low-pass filter
        let f = 2.0 * (PI * self.cutoff / self.sample_rate).sin();
        let q = 1.0 - self.resonance;

        for sample in buffer.iter_mut() {
            let input = *sample;

            // Filter calculation
            self.y1 += f * (input - self.y1 + q * (self.y1 - self.y2));
            self.y2 += f * (self.y1 - self.y2);

            *sample = self.y2;

            // Update state
            self.x2 = self.x1;
            self.x1 = input;
        }
    }
}

/// Parameter snapshot for Letta agent
#[wasm_bindgen]
#[derive(Clone)]
pub struct AudioParameters {
    timestamp: f64,
}

#[wasm_bindgen]
impl AudioParameters {
    #[wasm_bindgen(constructor)]
    pub fn new() -> AudioParameters {
        AudioParameters {
            timestamp: js_sys::Date::now(),
        }
    }

    pub fn to_json(&self) -> String {
        format!(r#"{{"timestamp": {}}}"#, self.timestamp)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_oscillator_creates() {
        let osc = Oscillator::new(44100.0);
        assert_eq!(osc.sample_rate, 44100.0);
    }

    #[test]
    fn test_filter_creates() {
        let filter = LowPassFilter::new(44100.0);
        assert_eq!(filter.sample_rate, 44100.0);
    }
}
