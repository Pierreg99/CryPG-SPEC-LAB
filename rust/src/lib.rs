//! Small, dependency-free native/WASM compatibility primitive.
//! Bit masks represent declared requirement sets, not full schema compatibility.
#[no_mangle]
pub extern "C" fn missing_requirements(required: u32, available: u32) -> u32 {
    required & !available
}
#[no_mangle]
pub extern "C" fn is_compatible(required: u32, available: u32) -> u32 {
    u32::from(missing_requirements(required, available) == 0)
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn exact_match() { assert_eq!(is_compatible(3,3),1); }
    #[test] fn missing_bit() { assert_eq!(missing_requirements(7,3),4); assert_eq!(is_compatible(7,3),0); }
    #[test] fn boundary() { assert_eq!(missing_requirements(u32::MAX,0),u32::MAX); assert_eq!(is_compatible(0,0),1); }
}
