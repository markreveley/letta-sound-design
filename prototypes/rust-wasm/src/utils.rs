//! Utility functions for WASM audio

use wasm_bindgen::prelude::*;

/// Log to browser console
#[wasm_bindgen]
pub fn log(s: &str) {
    web_sys::console::log_1(&s.into());
}

/// Clamp a value between min and max
pub fn clamp(value: f32, min: f32, max: f32) -> f32 {
    if value < min {
        min
    } else if value > max {
        max
    } else {
        value
    }
}

/// Linear interpolation
pub fn lerp(a: f32, b: f32, t: f32) -> f32 {
    a + (b - a) * t
}

/// Convert MIDI note to frequency
pub fn midi_to_freq(note: f32) -> f32 {
    440.0 * 2.0f32.powf((note - 69.0) / 12.0)
}

/// Convert frequency to MIDI note
pub fn freq_to_midi(freq: f32) -> f32 {
    69.0 + 12.0 * (freq / 440.0).log2()
}

/// Simple random number generator (for parameter exploration)
#[wasm_bindgen]
pub struct Random {
    seed: u32,
}

#[wasm_bindgen]
impl Random {
    #[wasm_bindgen(constructor)]
    pub fn new(seed: u32) -> Random {
        Random { seed }
    }

    /// Get next random float between 0 and 1
    pub fn next(&mut self) -> f32 {
        // Simple LCG
        self.seed = (1103515245u32.wrapping_mul(self.seed).wrapping_add(12345)) & 0x7fffffff;
        (self.seed as f32) / (0x7fffffff as f32)
    }

    /// Get random float in range
    pub fn range(&mut self, min: f32, max: f32) -> f32 {
        min + self.next() * (max - min)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_clamp() {
        assert_eq!(clamp(5.0, 0.0, 10.0), 5.0);
        assert_eq!(clamp(-5.0, 0.0, 10.0), 0.0);
        assert_eq!(clamp(15.0, 0.0, 10.0), 10.0);
    }

    #[test]
    fn test_midi_freq_conversion() {
        assert!((midi_to_freq(69.0) - 440.0).abs() < 0.001);
        assert!((freq_to_midi(440.0) - 69.0).abs() < 0.001);
    }

    #[test]
    fn test_random() {
        let mut rng = Random::new(12345);
        let val = rng.next();
        assert!(val >= 0.0 && val <= 1.0);
    }
}
