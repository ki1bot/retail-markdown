<script setup>
import {
  computed,
  nextTick,
  onBeforeUnmount,
  onMounted,
  ref,
  watch,
} from "vue";

import Chart from "chart.js/auto";

import { formatCompact, formatNumber } from "../utils/format";

const props = defineProps({
  title: {
    type: String,
    required: true,
  },

  data: {
    type: Object,
    required: true,
  },

  type: {
    type: String,
    default: "bar",
  },

  unit: {
    type: String,
    default: "",
  },

  description: {
    type: String,
    default: "",
  },

  horizontal: {
    type: Boolean,
    default: false,
  },

  height: {
    type: Number,
    default: 285,
  },

  digits: {
    type: Number,
    default: 2,
  },

  maxValue: {
    type: Number,
    default: undefined,
  },
});

const canvas = ref(null);

let chart = null;
let disposed = false;

const isHorizontal = computed(() => props.horizontal && props.type === "bar");

const hasData = computed(() =>
  props.data.datasets.some((dataset) =>
    dataset.data.some(
      (value) =>
        value !== null && value !== undefined && Number.isFinite(Number(value)),
    ),
  ),
);

const chartHeight = computed(() => {
  if (!isHorizontal.value) {
    return props.height;
  }

  const rows = props.data.labels.length;
  const datasets = props.data.datasets.length;

  const rowHeight = Math.max(34, datasets * 14 + 16);

  return Math.max(props.height, rows * rowHeight + 65);
});

function wrapLabel(value, maxLength = 18) {
  const words = String(value).split(/\s+/);

  const lines = [];
  let current = "";

  for (const word of words) {
    const next = current ? `${current} ${word}` : word;

    if (next.length > maxLength && current) {
      lines.push(current);
      current = word;
    } else {
      current = next;
    }
  }

  if (current) {
    lines.push(current);
  }

  return lines.length > 1 ? lines : lines[0] || "";
}

function tickLabel(value) {
  return `${formatCompact(value)}${props.unit}`;
}

function destroyChart() {
  if (chart) {
    chart.destroy();
    chart = null;
  }
}

async function drawChart() {
  await nextTick();

  if (disposed) {
    return;
  }

  destroyChart();

  if (!canvas.value || !hasData.value) {
    return;
  }

  const horizontal = isHorizontal.value;

  const categoryAxis = horizontal ? "y" : "x";
  const valueAxis = horizontal ? "x" : "y";

  const data = JSON.parse(JSON.stringify(props.data));

  if (props.type === "line") {
    data.datasets.forEach((dataset, index) => {
      dataset.borderWidth = 2.2;
      dataset.tension = 0;
      dataset.pointRadius = data.labels.length > 20 ? 0 : 3;

      dataset.pointHoverRadius = 5;

      dataset.borderDash = index === 0 ? [] : index === 1 ? [6, 4] : [3, 3];
    });
  }

  chart = new Chart(canvas.value, {
    type: props.type,

    data,

    options: {
      responsive: true,
      maintainAspectRatio: false,
      animation: false,

      indexAxis: horizontal ? "y" : "x",

      interaction: {
        mode: "index",
        axis: categoryAxis,
        intersect: false,
      },

      layout: {
        padding: {
          top: 5,
          right: 5,
          bottom: 0,
          left: 0,
        },
      },

      plugins: {
        legend: {
          display: data.datasets.length > 1,
          position: "bottom",

          labels: {
            color: "#65736a",
            usePointStyle: true,
            boxWidth: 7,
            boxHeight: 7,
            padding: 13,

            font: {
              size: 11,
              family: "Inter, Segoe UI, Arial, sans-serif",
            },
          },
        },

        tooltip: {
          backgroundColor: "#25382d",
          titleColor: "#ffffff",
          bodyColor: "#f5f7f5",
          padding: 11,
          cornerRadius: 7,
          displayColors: true,

          callbacks: {
            label(context) {
              const value = context.parsed[valueAxis];

              if (value === null || value === undefined) {
                return `${context.dataset.label}: —`;
              }

              return `${context.dataset.label}: ${formatNumber(
                value,
                props.digits,
              )}${props.unit}`;
            },
          },
        },
      },

      scales: {
        [categoryAxis]: {
          border: {
            display: false,
          },

          grid: {
            display: false,
          },

          ticks: {
            color: "#66756c",

            font: {
              size: 10,
            },

            autoSkip: !horizontal,
            maxTicksLimit: horizontal ? undefined : 8,
            minRotation: 0,
            maxRotation: horizontal ? 0 : 35,
            padding: 7,

            callback(value) {
              const label = this.getLabelForValue(value);

              if (horizontal) {
                return wrapLabel(label, this.chart.width < 430 ? 15 : 24);
              }

              return label;
            },
          },
        },

        [valueAxis]: {
          beginAtZero: true,
          suggestedMax: props.maxValue,

          border: {
            display: false,
          },

          grid: {
            color: "#edf0ee",
          },

          ticks: {
            color: "#66756c",

            font: {
              size: 10,
            },

            maxTicksLimit: 6,
            padding: 6,
            callback: tickLabel,
          },
        },
      },
    },
  });
}

onMounted(drawChart);

watch(
  () => [
    props.data,
    props.type,
    props.horizontal,
    props.unit,
    props.digits,
    props.maxValue,
  ],
  drawChart,
  {
    deep: true,
    flush: "post",
  },
);

onBeforeUnmount(() => {
  disposed = true;
  destroyChart();
});
</script>

<template>
  <section class="panel chart-panel">
    <div class="min-w-0">
      <h3 class="chart-heading">
        {{ title }}
      </h3>

      <p v-if="description" class="chart-description">
        {{ description }}
      </p>
    </div>

    <div
      v-if="hasData"
      class="chart-canvas"
      :class="{
        'is-horizontal': isHorizontal,
      }"
      :style="{
        '--chart-height': `${chartHeight}px`,
      }"
    >
      <canvas ref="canvas" role="img" :aria-label="title"></canvas>
    </div>

    <div
      v-else
      class="flex min-h-48 items-center justify-center text-sm text-[#68766e]"
    >
      Data grafik tidak tersedia.
    </div>
  </section>
</template>
