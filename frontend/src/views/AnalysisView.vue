<script setup>
import StatCard from "../components/StatCard.vue";
import ChartPanel from "../components/ChartPanel.vue";
import Notice from "../components/Notice.vue";

import { makeChart } from "../utils/chart";

import { formatNumber, formatPercent } from "../utils/format";

defineProps({
  data: {
    type: Object,
    required: true,
  },
});

const metrics = [
  {
    key: "MAE",
    title: "Mean Absolute Error",
    unit: "",
  },
  {
    key: "RMSE",
    title: "Root Mean Squared Error",
    unit: "",
  },
  {
    key: "WAPE",
    title: "Weighted Absolute Percentage Error",
    unit: "%",
  },
  {
    key: "Poisson Deviance",
    title: "Mean Poisson Deviance",
    unit: "",
  },
];
</script>

<template>
  <div class="space-y-6">
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard label="Algoritma" :value="data.meta.model" />

      <StatCard
        label="Training"
        :value="formatNumber(data.meta.training_rows)"
        detail="Observasi panel"
      />

      <StatCard
        label="Validation"
        :value="formatNumber(data.meta.validation_rows)"
        detail="Observasi panel"
      />

      <StatCard
        label="Testing"
        :value="formatNumber(data.meta.testing_rows)"
        detail="Observasi panel"
      />
    </div>

    <Notice type="warning">
      Ketidaksesuaian harga inventori dan transaksi:
      {{ formatPercent(data.meta.price_mismatch) }}. Model masih merupakan
      prototipe penelitian, bukan sistem penetapan harga otomatis.
    </Notice>

    <div class="grid grid-cols-1 gap-5 xl:grid-cols-2">
      <ChartPanel
        title="Estimasi elastisitas harga per kategori"
        :data="
          makeChart(data.model.elasticity, 'category', [
            ['final', 'Elastisitas'],
          ])
        "
      />

      <ChartPanel
        title="Perbandingan elastisitas antarperiode"
        :data="
          makeChart(data.model.elasticity, 'category', [
            ['before', 'Sebelum testing'],
            ['final', 'Model final'],
          ])
        "
      />

      <ChartPanel
        title="Penjualan aktual dan prediksi"
        type="line"
        :data="
          makeChart(data.model.weekly_test, 'week', [
            ['actual', 'Aktual'],
            ['prediction_price', 'Model dengan harga'],
            ['prediction_baseline', 'Model tanpa harga'],
          ])
        "
      />

      <ChartPanel
        title="Dukungan variasi harga"
        :data="
          makeChart(data.model.elasticity, 'category', [
            ['support', 'Kombinasi SKU dan toko'],
          ])
        "
      />

      <ChartPanel
        v-for="metric in metrics"
        :key="metric.key"
        :title="metric.title"
        :unit="metric.unit"
        :data="
          makeChart(data.model.metrics, 'Model', [[metric.key, metric.title]])
        "
      />
    </div>
  </div>
</template>
