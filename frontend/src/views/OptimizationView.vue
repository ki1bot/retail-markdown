<script setup>
import { computed } from "vue";

import StatCard from "../components/StatCard.vue";
import ChartPanel from "../components/ChartPanel.vue";
import Notice from "../components/Notice.vue";

import { makeChart, strategyChart, labelWeeks } from "../utils/chart";

import { formatNumber, formatPercent } from "../utils/format";

const props = defineProps({
  data: {
    type: Object,
    required: true,
  },
});

const portfolio = computed(() => props.data.portfolio);

const weekly = computed(() =>
  labelWeeks(
    portfolio.value.weekly.filter((row) => row.strategy === "dynamic"),
  ),
);

const summary = computed(() =>
  portfolio.value.summary.find((row) => row.strategy === "dynamic"),
);

const target = computed(() =>
  weekly.value.map((row) => ({
    ...row,
    target: (row.week / 4) * 100,
  })),
);

const feasibility = computed(() => [
  {
    status: "Target layak",
    count: portfolio.value.feasible_count,
  },
  {
    status: "Target tidak layak",
    count: portfolio.value.candidate_count - portfolio.value.feasible_count,
  },
]);
</script>

<template>
  <div class="space-y-6">
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard
        label="Stok awal"
        :value="formatNumber(portfolio.initial_stock)"
      />

      <StatCard
        label="Estimasi stok tersisa"
        :value="formatNumber(summary.remaining, 2)"
      />

      <StatCard
        label="Sell-through rate"
        :value="formatPercent(summary.sell_through)"
      />

      <StatCard
        label="Estimasi laba kotor"
        :value="formatNumber(summary.profit, 2)"
        detail="Satuan mata uang dataset"
      />
    </div>

    <Notice
      :type="
        portfolio.feasible_count === portfolio.candidate_count
          ? 'info'
          : 'warning'
      "
    >
      {{ formatNumber(portfolio.feasible_count) }}
      dari
      {{ formatNumber(portfolio.candidate_count) }}
      kandidat diperkirakan habis dalam empat minggu berdasarkan skenario harga
      yang diperbolehkan.
    </Notice>

    <div class="grid grid-cols-1 gap-5 xl:grid-cols-2">
      <ChartPanel
        title="Rekomendasi diskon mingguan"
        type="line"
        unit="%"
        description="Rata-rata diskon tertimbang stok awal minggu."
        :data="makeChart(weekly, 'week_label', [['discount', 'Diskon']])"
      />

      <ChartPanel
        title="Estimasi permintaan dan unit terjual"
        :data="
          makeChart(weekly, 'week_label', [
            ['demand', 'Permintaan'],
            ['sold', 'Unit terjual'],
          ])
        "
      />

      <ChartPanel
        title="Perubahan stok mingguan"
        type="line"
        :data="
          makeChart(weekly, 'week_label', [
            ['beginning', 'Stok awal minggu'],
            ['remaining', 'Stok akhir minggu'],
          ])
        "
      />

      <ChartPanel
        title="Estimasi laba kotor mingguan"
        :data="makeChart(weekly, 'week_label', [['profit', 'Laba kotor']])"
      />

      <ChartPanel
        title="Sell-through rate dan target bisnis"
        type="line"
        unit="%"
        :data="
          makeChart(target, 'week_label', [
            ['sell_through', 'Estimasi'],
            ['target', 'Target kumulatif'],
          ])
        "
      />

      <ChartPanel
        title="Perbandingan laba antarstrategi"
        :data="
          makeChart(portfolio.summary, 'label', [['profit', 'Total laba']])
        "
      />

      <ChartPanel
        title="Perbandingan sisa stok antarstrategi"
        :data="
          makeChart(portfolio.summary, 'label', [['remaining', 'Sisa stok']])
        "
      />

      <ChartPanel
        title="Penurunan stok antarstrategi"
        type="line"
        :data="strategyChart(portfolio, 'remaining')"
      />

      <ChartPanel
        title="Perbandingan sell-through rate"
        unit="%"
        :data="
          makeChart(portfolio.summary, 'label', [
            ['sell_through', 'Sell-through rate'],
          ])
        "
      />

      <ChartPanel
        title="Kelayakan target penghabisan stok"
        :data="makeChart(feasibility, 'status', [['count', 'Jumlah kandidat']])"
      />
    </div>
  </div>
</template>
