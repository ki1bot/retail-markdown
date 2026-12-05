<script setup>
defineProps({
  name: {
    type: String,
    required: true,
  },
  size: {
    type: [Number, String],
    default: 20,
  },
});

const paths = {
  logo: ["M5 20V13", "M12 20V8", "M19 20V3"],

  dashboard: ["M3 3h7v7H3z", "M14 3h7v7h-7z", "M14 14h7v7h-7z", "M3 14h7v7H3z"],

  chart: ["M3 3v18h18", "m7 14 5-5 4 4 7-8"],

  tag: ["M20 13.5 13.5 20 3 9.5V3h6.5L20 13.5Z", "M7.5 7.5h.01"],

  sliders: ["M4 6h16", "M4 12h16", "M4 18h16", "M8 3v6", "M16 9v6", "M10 15v6"],

  box: ["m12 3 9 5-9 5-9-5 9-5Z", "M3 8v9l9 5 9-5V8", "M12 13v9"],

  layers: ["m12 3 10 6-10 6L2 9l10-6Z", "m2 13 10 6 10-6", "m2 17 10 6 10-6"],

  wallet: [
    "M3 5h16a2 2 0 0 1 2 2v12H5a2 2 0 0 1-2-2V5Z",
    "M21 10h-6v5h6",
    "M3 5 17 2v3",
  ],

  calendar: ["M4 5h16v16H4z", "M8 3v4", "M16 3v4", "M4 10h16"],

  refresh: ["M20 4v6h-6", "M20 10a8 8 0 1 0-1 7"],

  menu: ["M4 6h16", "M4 12h16", "M4 18h16"],

  sidebar: ["M3 4h18v16H3z", "M9 4v16"],

  sidebarClose: ["M3 4h18v16H3z", "M9 4v16", "m15 9-3 3 3 3"],

  close: ["m6 6 12 12", "M18 6 6 18"],

  search: ["M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14Z", "m16 16 5 5"],

  check: ["m5 12 4 4L19 6"],

  info: ["M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20Z", "M12 11v5", "M12 7h.01"],

  alert: ["m12 3 10 18H2L12 3Z", "M12 9v4", "M12 17h.01"],

  target: [
    "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20Z",
    "M12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12Z",
    "M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z",
  ],

  arrow: ["M5 12h14", "m13 6 6 6-6 6"],

  chevronRight: ["m9 18 6-6-6-6"],
};
</script>

<template>
  <svg
    :width="size"
    :height="size"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.7"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
    class="shrink-0"
  >
    <path
      v-for="(path, index) in paths[name] || paths.info"
      :key="index"
      :d="path"
    />
  </svg>
</template>
