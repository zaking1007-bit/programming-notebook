(function (root) {
  const EARTH_RADIUS_METERS = 6371000;

  function distanceMeters(first, second) {
    const values = [
      first?.latitude,
      first?.longitude,
      second?.latitude,
      second?.longitude
    ];
    if (!values.every(Number.isFinite)
      || Math.abs(first.latitude) > 90
      || Math.abs(second.latitude) > 90
      || Math.abs(first.longitude) > 180
      || Math.abs(second.longitude) > 180) {
      throw new TypeError('Coordinates must contain valid latitude and longitude values.');
    }

    const radians = value => value * Math.PI / 180;
    const latitudeDelta = radians(second.latitude - first.latitude);
    const longitudeDelta = radians(second.longitude - first.longitude);
    const latitude1 = radians(first.latitude);
    const latitude2 = radians(second.latitude);
    const haversine = Math.sin(latitudeDelta / 2) ** 2
      + Math.cos(latitude1) * Math.cos(latitude2) * Math.sin(longitudeDelta / 2) ** 2;

    return EARTH_RADIUS_METERS * 2 * Math.atan2(
      Math.sqrt(haversine),
      Math.sqrt(1 - haversine)
    );
  }

  function isWithinArrivalRadius(position, destination, radiusMeters) {
    if (!Number.isFinite(position?.accuracy) || position.accuracy < 0) {
      throw new TypeError('Position accuracy must be a non-negative finite number.');
    }
    if (!Number.isFinite(radiusMeters) || radiusMeters <= 0) {
      throw new RangeError('Arrival radius must be a positive finite number.');
    }

    return distanceMeters(position, destination) + position.accuracy <= radiusMeters;
  }

  root.WAYMARK_LOCATION = { distanceMeters, isWithinArrivalRadius };
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = root.WAYMARK_LOCATION;
  }
})(globalThis);
