<script setup>
import { ref, watch, onMounted, onBeforeUnmount } from "vue";

import Chart from "chart.js/auto";

import { formatNumber } from "../utils/format";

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
});

const canvas = ref(null);

let chart = null;

function drawChart() {
  if (!canvas.value) {
    return;
  }

  chart?.destroy();

  chart = new Chart(canvas.value, {
    type: props.type,

    data: JSON.parse(JSON.stringify(props.data)),

    options: {
      responsive: true,

      maintainAspectRatio: false,

      animation: false,

      interaction: {
        mode: "index",
        intersect: false,
      },

      plugins: {
        legend: {
          display: props.data.datasets.length > 1,

          position: "bottom",

          labels: {
            usePointStyle: true,
            boxWidth: 8,
            padding: 18,
          },
        },

        tooltip: {
          callbacks: {
            label(context) {
              return `${context.dataset.label}: ${formatNumber(context.parsed.y, 2)}${props.unit}`;
            },
          },
        },
      },

      scales: {
        x: {
          grid: {
            display: false,
          },

          ticks: {
            maxRotation: 45,
            autoSkip: true,
            maxTicksLimit: 12,
          },
        },

        y: {
          beginAtZero: true,

          grid: {
            color: "#f1f5f9",
          },

          ticks: {
            callback(value) {
              return formatNumber(value, 2) + props.unit;
            },
          },
        },
      },
    },
  });
}

onMounted(drawChart);

watch(() => [props.data, props.type, props.unit], drawChart, {
  deep: true,
  flush: "post",
});

onBeforeUnmount(() => {
  chart?.destroy();
});
</script>

<template>
  <section class="min-w-0 rounded-lg border border-slate-200 bg-white p-5">
    <h3 class="text-sm font-semibold text-slate-800">
      {{ title }}
    </h3>

    <p v-if="description" class="mt-1 text-xs leading-relaxed text-slate-500">
      {{ description }}
    </p>

    <div class="relative mt-5 h-72 w-full">
      <canvas ref="canvas" role="img" :aria-label="title"></canvas>
    </div>
  </section>
</template>
