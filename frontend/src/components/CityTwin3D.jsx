import React, { useEffect, useRef } from 'react';
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { zoneLayerColor } from '../utils/metrics';

/**
 * Interactive Three.js 3D Digital City for Hyderabad zones.
 * Supports zoom, rotate, pan, condition layer tinting, and clickable zone selection.
 */
export function CityTwin3D({ zones = [], activeLayer = 'traffic', selectedCode, onSelectZone }) {
  const containerRef = useRef(null);
  const selectRef = useRef(onSelectZone);
  selectRef.current = onSelectZone;

  useEffect(() => {
    const container = containerRef.current;
    if (!container) return;

    const width = container.clientWidth || 720;
    const height = container.clientHeight || 430;

    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x060b16);
    scene.fog = new THREE.FogExp2(0x060b16, 0.0085);

    const camera = new THREE.PerspectiveCamera(46, width / height, 0.5, 400);
    camera.position.set(40, 38, 46);

    const renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(width, height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    container.innerHTML = '';
    container.appendChild(renderer.domElement);

    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.06;
    controls.maxPolarAngle = Math.PI / 2.15;
    controls.minDistance = 16;
    controls.maxDistance = 110;

    // Lighting
    scene.add(new THREE.AmbientLight(0x94a3b8, 0.85));
    const dirLight = new THREE.DirectionalLight(0x7dd3fc, 1.4);
    dirLight.position.set(35, 55, 25);
    scene.add(dirLight);

    // Base ground grid
    const grid = new THREE.GridHelper(110, 44, 0x1e3a5f, 0x0f1f36);
    scene.add(grid);

    // Hussain Sagar decorative lake disc
    const lakeGeo = new THREE.CircleGeometry(4.2, 32);
    const lakeMat = new THREE.MeshStandardMaterial({
      color: 0x0ea5e9,
      emissive: 0x0369a1,
      emissiveIntensity: 0.35,
      transparent: true,
      opacity: 0.65,
    });
    const lake = new THREE.Mesh(lakeGeo, lakeMat);
    lake.rotation.x = -Math.PI / 2;
    lake.position.set(7, 0.05, -4);
    scene.add(lake);

    const pickables = [];
    zones.forEach((zone) => {
      const color = zoneLayerColor(zone, activeLayer);
      const isSelected = zone.code === selectedCode;
      const baseHeight = Math.max(3, (zone.building_height_m || 24) * 0.22);

      const group = new THREE.Group();
      group.position.set(zone.grid_x || 0, 0, zone.grid_z || 0);

      // Zone pad
      const padGeo = new THREE.CylinderGeometry(3.5, 3.8, 0.4, 24);
      const padMat = new THREE.MeshStandardMaterial({
        color,
        emissive: color,
        emissiveIntensity: isSelected ? 0.65 : 0.25,
        transparent: true,
        opacity: isSelected ? 0.9 : 0.45,
      });
      const pad = new THREE.Mesh(padGeo, padMat);
      pad.position.y = 0.2;
      pad.userData = { zoneCode: zone.code };
      group.add(pad);
      pickables.push(pad);

      // Cluster of extruded towers representing neighborhood skyline
      const offsets = [
        [0, 0, 1.0],
        [-1.3, 0.9, 0.65],
        [1.3, -0.8, 0.72],
        [0.9, 1.2, 0.52],
        [-1.1, -1.1, 0.58],
      ];
      offsets.forEach(([ox, oz, scale]) => {
        const h = baseHeight * scale;
        const geo = new THREE.BoxGeometry(1.15, h, 1.15);
        const mat = new THREE.MeshStandardMaterial({
          color: isSelected ? 0xe0f2fe : 0x1e293b,
          emissive: color,
          emissiveIntensity: isSelected ? 0.55 : 0.22,
          roughness: 0.35,
          metalness: 0.55,
        });
        const tower = new THREE.Mesh(geo, mat);
        tower.position.set(ox, h / 2 + 0.35, oz);
        tower.userData = { zoneCode: zone.code };
        group.add(tower);
        pickables.push(tower);
      });

      scene.add(group);
    });

    // Subtle arterial road links between neighboring zones
    const roadMat = new THREE.LineBasicMaterial({ color: 0x334155, transparent: true, opacity: 0.7 });
    for (let i = 0; i < zones.length; i += 1) {
      for (let j = i + 1; j < zones.length; j += 1) {
        const a = zones[i];
        const b = zones[j];
        const dx = (a.grid_x || 0) - (b.grid_x || 0);
        const dz = (a.grid_z || 0) - (b.grid_z || 0);
        if (Math.hypot(dx, dz) < 16.5) {
          const pts = [
            new THREE.Vector3(a.grid_x || 0, 0.15, a.grid_z || 0),
            new THREE.Vector3(b.grid_x || 0, 0.15, b.grid_z || 0),
          ];
          scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), roadMat));
        }
      }
    }

    const raycaster = new THREE.Raycaster();
    const pointer = new THREE.Vector2();
    const onPointerDown = (event) => {
      const rect = renderer.domElement.getBoundingClientRect();
      pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
      pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
      raycaster.setFromCamera(pointer, camera);
      const hits = raycaster.intersectObjects(pickables, false);
      if (hits.length > 0 && hits[0].object.userData?.zoneCode) {
        selectRef.current?.(hits[0].object.userData.zoneCode);
      }
    };
    renderer.domElement.addEventListener('pointerdown', onPointerDown);

    const onResize = () => {
      if (!container) return;
      const w = container.clientWidth || 720;
      const h = container.clientHeight || 430;
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    };
    window.addEventListener('resize', onResize);

    let rafId = 0;
    const animate = () => {
      rafId = requestAnimationFrame(animate);
      controls.update();
      renderer.render(scene, camera);
    };
    animate();

    return () => {
      cancelAnimationFrame(rafId);
      window.removeEventListener('resize', onResize);
      renderer.domElement.removeEventListener('pointerdown', onPointerDown);
      controls.dispose();
      renderer.dispose();
    };
  }, [zones, activeLayer, selectedCode]);

  return (
    <div
      ref={containerRef}
      className="w-full h-[430px] rounded-xl overflow-hidden border border-borderline bg-obsidian"
      aria-label="Interactive 3D Hyderabad digital city viewport"
    />
  );
}
