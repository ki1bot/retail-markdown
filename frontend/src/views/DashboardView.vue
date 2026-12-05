<script setup>
import { computed } from "vue";

import StatCard from "../components/StatCard.vue";
import ChartGrid from "../components/ChartGrid.vue";
import AppIcon from "../components/AppIcon.vue";

import { chartSpec, chartColors, labelDates } from "../utils/chart";

import { formatNumber } from "../utils/format";

const props = defineProps({
  data: {
    type: Object,
    required: true,
  },
});

defineEmits(["navigate"]);

const overview = computed(() => props.data.overview);

const stats = computed(() => [
  {
    label: "Stok tersedia",
    value: formatNumber(overview.value.stock),
    detail: "Unit persediaan valid",
    icon: "box",
  },
  {
    label: "Produk tersedia",
    value: formatNumber(overview.value.sku_count),
    detail: "SKU unik",
    icon: "layers",
  },
  {
    label: "Penjualan neto",
    value: formatNumber(overview.value.sales_units),
    detail: "Unit terjual historis",
    icon: "chart",
  },
  {
    label: "Laba kotor",
    value: formatNumber(overview.value.profit, 2),
    detail: "Satuan mata uang dataset",
    icon: "wallet",
    tone: "positive",
  },
]);

const charts = computed(() => {
  const history = props.data.history;
  const weekly = labelDates(history.weekly_sales);

  return [
    chartSpec(
      "Tren penjualan mingguan",
      weekly,
      "date_label",
      [["units", "Penjualan neto"]],
      {
        type: "line",
        fullWidth: true,
        height: 300,
        digits: 0,
      },
    ),

    chartSpec(
      "Persediaan berdasarkan kategori",
      history.stock_category,
      "category",
      [["stock", "Stok"]],
      {
        horizontal: true,
        digits: 0,
      },
    ),

    chartSpec(
      "Nilai persediaan berdasarkan kategori",
      history.stock_category,
      "category",
      [["value", "Nilai persediaan", chartColors.blue]],
      {
        horizontal: true,
      },
    ),

    chartSpec(
      "Pendapatan dan laba kotor",
      weekly,
      "date_label",
      [
        ["revenue", "Pendapatan", chartColors.blue],
        ["profit", "Laba kotor", chartColors.green],
      ],
      {
        type: "line",
        fullWidth: true,
        height: 300,
      },
    ),

    chartSpec(
      "Persediaan berdasarkan status harga",
      history.stock_status,
      "status",
      [["stock", "Stok"]],
      {
        horizontal: true,
        digits: 0,
      },
    ),

    chartSpec(
      "Laba kotor berdasarkan jenis penjualan",
      history.sales_type,
      "sales_type",
      [["profit", "Laba kotor"]],
      {
        horizontal: true,
      },
    ),
  ];
});

const eligiblePercentage = computed(() =>
  overview.value.clearance_count > 0
    ? (overview.value.eligible_count / overview.value.clearance_count) * 100
    : 0,
);
</script>

<template>
  <div class="space-y-6">
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard v-for="stat in stats" :key="stat.label" v-bind="stat" />
    </div>

    <section class="panel p-5 sm:p-6">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <h3 class="text-sm font-semibold text-slate-800">Kandidat clearance</h3>

        <button
          type="button"
          class="flex items-center gap-2 text-xs font-semibold text-brand-800 hover:text-brand-600"
          @click="$emit('navigate', 'optimization')"
        >
          Lihat optimasi
          <AppIcon name="arrow" :size="15" />
        </button>
      </div>

      <div class="mt-5 grid grid-cols-1 gap-5 sm:grid-cols-3">
        <div>
          <p class="text-xs text-slate-500">Total kandidat</p>

          <p class="number-value mt-2 text-2xl font-semibold">
            {{ formatNumber(overview.clearance_count) }}
          </p>
        </div>

        <div>
          <p class="text-xs text-slate-500">Memenuhi kriteria</p>

          <p class="number-value mt-2 text-2xl font-semibold text-brand-800">
            {{ formatNumber(overview.eligible_count) }}
          </p>
        </div>

        <div>
          <p class="text-xs text-slate-500">Stok untuk optimasi</p>

          <p class="number-value mt-2 text-2xl font-semibold">
            {{ formatNumber(overview.eligible_stock) }}
          </p>
        </div>
      </div>

      <div class="mt-5 h-2 overflow-hidden rounded-full bg-slate-100">
        <div
          class="h-full rounded-full bg-brand-700"
          :style="{
            width: `${Math.min(eligiblePercentage, 100)}%`,
          }"
        ></div>
      </div>

      <p class="mt-2 text-xs text-slate-400">
        {{ formatNumber(eligiblePercentage, 1) }}% kandidat memenuhi kriteria
        optimasi.
      </p>
    </section>

    <ChartGrid :items="charts" />
  </div>
</template>
