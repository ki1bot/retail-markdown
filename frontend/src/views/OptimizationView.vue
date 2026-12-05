<script setup>
import { computed } from "vue";

import StatCard from "../components/StatCard.vue";
import ChartGrid from "../components/ChartGrid.vue";
import Notice from "../components/Notice.vue";
import WeeklyPlan from "../components/WeeklyPlan.vue";

import {
  chartSpec,
  chartColors,
  labelWeeks,
  strategyChart,
} from "../utils/chart";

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
    portfolio.value.weekly
      .filter((row) => row.strategy === "dynamic")
      .sort((a, b) => a.week - b.week),
  ),
);

const summary = computed(() =>
  portfolio.value.summary.find((row) => row.strategy === "dynamic"),
);

const stats = computed(() => [
  {
    label: "Stok awal",
    value: formatNumber(portfolio.value.initial_stock),
    detail: "Unit kandidat yang memenuhi kriteria",
    icon: "box",
  },
  {
    label: "Estimasi sisa stok",
    value: formatNumber(summary.value.remaining, 2),
    detail: "Akhir minggu keempat",
    icon: "layers",
  },
  {
    label: "Sell-through rate",
    value: formatPercent(summary.value.sell_through),
    detail: "Target bisnis 100%",
    icon: "target",
    tone: summary.value.sell_through >= 100 - 1e-8 ? "positive" : "warning",
  },
  {
    label: "Estimasi laba kotor",
    value: formatNumber(summary.value.profit, 2),
    detail: "Satuan mata uang dataset",
    icon: "wallet",
    tone: "positive",
  },
]);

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

const charts = computed(() => [
  chartSpec(
    "Rekomendasi diskon mingguan",
    weekly.value,
    "week_label",
    [["discount", "Diskon"]],
    {
      type: "line",
      unit: "%",
      description: "Rata-rata tertimbang stok awal minggu.",
    },
  ),

  chartSpec("Estimasi permintaan dan penjualan", weekly.value, "week_label", [
    ["demand", "Permintaan", chartColors.blue],
    ["sold", "Unit terjual", chartColors.green],
  ]),

  chartSpec(
    "Perubahan persediaan",
    weekly.value,
    "week_label",
    [
      ["beginning", "Stok awal", chartColors.gray],
      ["remaining", "Stok tersisa", chartColors.green],
    ],
    {
      type: "line",
    },
  ),

  chartSpec("Estimasi laba kotor mingguan", weekly.value, "week_label", [
    ["profit", "Laba kotor"],
  ]),

  chartSpec(
    "Sell-through rate dan target bisnis",
    target.value,
    "week_label",
    [
      ["sell_through", "Estimasi", chartColors.green],
      ["target", "Target", chartColors.gray],
    ],
    {
      type: "line",
      unit: "%",
      maxValue: 100,
    },
  ),

  chartSpec(
    "Kelayakan penghabisan stok",
    feasibility.value,
    "status",
    [["count", "Jumlah kandidat", chartColors.blue]],
    {
      horizontal: true,
      digits: 0,
    },
  ),

  chartSpec(
    "Perbandingan laba antarstrategi",
    portfolio.value.summary,
    "label",
    [["profit", "Total laba"]],
    {
      horizontal: true,
    },
  ),

  chartSpec(
    "Perbandingan sisa stok antarstrategi",
    portfolio.value.summary,
    "label",
    [["remaining", "Sisa stok", chartColors.amber]],
    {
      horizontal: true,
    },
  ),

  {
    title: "Penurunan persediaan antarstrategi",
    type: "line",
    data: strategyChart(portfolio.value, "remaining"),
    fullWidth: true,
    height: 300,
  },

  chartSpec(
    "Perbandingan sell-through rate",
    portfolio.value.summary,
    "label",
    [["sell_through", "Sell-through rate"]],
    {
      horizontal: true,
      unit: "%",
      fullWidth: true,
      height: 220,
    },
  ),
]);
</script>

<template>
  <div class="space-y-6">
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard v-for="stat in stats" :key="stat.label" v-bind="stat" />
    </div>

    <Notice
      :type="
        portfolio.feasible_count === portfolio.candidate_count
          ? 'success'
          : 'warning'
      "
    >
      {{ formatNumber(portfolio.feasible_count) }} dari
      {{ formatNumber(portfolio.candidate_count) }} kandidat diperkirakan habis
      dalam empat minggu.
    </Notice>

    <WeeklyPlan :rows="weekly" />

    <ChartGrid :items="charts" />
  </div>
</template>
