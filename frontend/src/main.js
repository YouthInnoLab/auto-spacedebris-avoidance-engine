/* global Cesium */
const viewer = new Cesium.Viewer("cesiumContainer", {
  animation: true,
  timeline: true,
  shouldAnimate: true,
});

viewer.scene.globe.enableLighting = true;
viewer.clock.multiplier = 30;

const sat = viewer.entities.add({
  id: "primary_sat",
  name: "Primary Satellite",
  position: Cesium.Cartesian3.fromDegrees(-75.0, 20.0, 550000),
  point: { pixelSize: 10, color: Cesium.Color.CYAN },
});

const debris = viewer.entities.add({
  id: "debris_1",
  name: "Debris Object",
  position: Cesium.Cartesian3.fromDegrees(-72.0, 18.0, 552000),
  point: { pixelSize: 8, color: Cesium.Color.ORANGE },
});

viewer.entities.add({
  name: "Planned Avoidance Burn",
  polyline: {
    positions: [
      Cesium.Cartesian3.fromDegrees(-75.0, 20.0, 550000),
      Cesium.Cartesian3.fromDegrees(-74.0, 21.0, 553000),
    ],
    width: 3,
    material: Cesium.Color.LIME,
  },
});

viewer.zoomTo([sat, debris]);
