/** Pure unit conversion utilities for telemetry displays. */

export function kmphToMs(kmph) {
  return Number((Number(kmph || 0) / 3.6).toFixed(2));
}

export function celsiusToFahrenheit(c) {
  return Number(((Number(c || 0) * 9) / 5 + 32).toFixed(1));
}

export function mmToInches(mm) {
  return Number((Number(mm || 0) / 25.4).toFixed(2));
}
