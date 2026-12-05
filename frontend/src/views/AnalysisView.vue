<script setup>
import { computed } from "vue";

import StatCard from "../components/StatCard.vue";
import ChartGrid from "../components/ChartGrid.vue";
import Notice from "../components/Notice.vue";

import { chartSpec, chartColors, labelDates } from "../utils/chart";

import { formatNumber, formatPercent } from "../utils/format";

const props = defineProps({
  data: {
    type: Object,
    required: true,
  },
});

const metrics = [
  {
    key: "MAE",
    title: "Mean Absolute Error",
    digits: 4,
  },
  {
    key: "RMSE",
    title: "Root Mean Squared Error",
    digits: 4,
  },
  {
    key: "WAPE",
    title: "Weighted Absolute Percentage Error",
    unit: "%",
    digits: 2,
  },
  {
    key: "Poisson Deviance",
    title: "Mean Poisson Deviance",
    digits: 4,
  },
];

const stats = computed(() => [
  {
    label: "Algoritma",
    value: props.data.meta.model,
    icon: "chart",
  },
  {
    label: "Training",
    value: formatNumber(props.data.meta.training_rows),
    detail: "Observasi panel",
    icon: "layers",
  },
  {
    label: "Validation",
    value: formatNumber(props.data.meta.validation_rows),
    detail: "Observasi panel",
    icon: "layers",
  },
  {
    label: "Testing",
    value: formatNumber(props.data.meta.testing_rows),
    detail: "Observasi panel",
    icon: "target",
  },
]);

const charts = computed(() => {
  const model = props.data.model;

  const elasticity = [...model.elasticity].sort((a, b) => a.final - b.final);

  return [
    chartSpec(
      "Penjualan aktual dan prediksi",
      labelDates(model.weekly_test),
      "date_label",
      [
        ["actual", "Aktual", chartColors.green],
        ["prediction_price", "Model dengan harga", chartColors.blue],
        ["prediction_baseline", "Model tanpa harga", chartColors.gray],
      ],
      {
        type: "line",
        fullWidth: true,
        height: 310,
      },
    ),

    chartSpec(
      "Estimasi elastisitas harga",
      elasticity,
      "category",
      [["final", "Elastisitas"]],
      {
        horizontal: true,
        digits: 3,
      },
    ),

    chartSpec(
      "Perbandingan elastisitas antarperiode",
      elasticity,
      "category",
      [
        ["before", "Sebelum testing", chartColors.gray],
        ["final", "Model final", chartColors.green],
      ],
      {
        horizontal: true,
        height: 390,
        digits: 3,
      },
    ),

    chartSpec(
      "Dukungan variasi harga",
      model.elasticity,
      "category",
      [["support", "Kombinasi SKU dan toko"]],
      {
        horizontal: true,
        digits: 0,
      },
    ),

    chartSpec(
      "Kelayakan kategori untuk simulasi",
      [
        {
          label: "Memenuhi kriteria",
          value: model.elasticity.filter(
            (row) => row.eligible_category === true,
          ).length,
        },
        {
          label: "Tidak memenuhi kriteria",
          value: model.elasticity.filter(
            (row) => row.eligible_category !== true,
          ).length,
        },
      ],
      "label",
      [["value", "Kategori"]],
      {
        horizontal: true,
        digits: 0,
      },
    ),
  ];
});

const evaluationCharts = computed(() =>
  metrics.map((metric) =>
    chartSpec(
      metric.title,
      props.data.model.metrics,
      "Model",
      [[metric.key, metric.title, chartColors.blue]],
      {
        horizontal: true,
        unit: metric.unit || "",
        digits: metric.digits,
        height: 200,
      },
    ),
  ),
);
</script>

<template>
  <div class="space-y-6">
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard v-for="stat in stats" :key="stat.label" v-bind="stat" />
    </div>

    <Notice type="warning">
      Ketidaksesuaian harga inventori dan transaksi:
      {{ formatPercent(data.meta.price_mismatch) }}.
    </Notice>

    <ChartGrid :items="charts" />

    <section>
      <h3 class="mb-4 text-base font-semibold text-slate-800">
        Evaluasi model
      </h3>

      <ChartGrid :items="evaluationCharts" />
    </section>
  </div>
</template>
