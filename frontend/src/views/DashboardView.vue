<script setup>
import StatCard from "../components/StatCard.vue";
import ChartPanel from "../components/ChartPanel.vue";

import { makeChart } from "../utils/chart";
import { formatNumber } from "../utils/format";

defineProps({
  data: {
    type: Object,
    required: true,
  },
});
</script>

<template>
  <div class="space-y-6">
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <StatCard
        label="Stok tersedia"
        :value="formatNumber(data.overview.stock)"
        detail="Persediaan valid pada akhir pengamatan"
      />

      <StatCard
        label="Produk tersedia"
        :value="formatNumber(data.overview.sku_count)"
        detail="SKU unik dengan stok positif"
      />

      <StatCard
        label="Penjualan neto"
        :value="formatNumber(data.overview.sales_units)"
        detail="Unit penjualan historis"
      />

      <StatCard
        label="Laba kotor historis"
        :value="formatNumber(data.overview.profit, 2)"
        detail="Satuan mata uang dataset"
      />
    </div>

    <div class="grid grid-cols-1 gap-5 xl:grid-cols-2">
      <ChartPanel
        title="Tren penjualan mingguan"
        type="line"
        :data="
          makeChart(data.history.weekly_sales, 'week', [
            ['units', 'Unit terjual'],
          ])
        "
      />

      <ChartPanel
        title="Stok berdasarkan kategori"
        :data="
          makeChart(data.history.stock_category, 'category', [
            ['stock', 'Stok'],
          ])
        "
      />

      <ChartPanel
        title="Pendapatan dan laba kotor mingguan"
        type="line"
        :data="
          makeChart(data.history.weekly_sales, 'week', [
            ['revenue', 'Pendapatan'],
            ['profit', 'Laba kotor'],
          ])
        "
      />

      <ChartPanel
        title="Stok berdasarkan status harga"
        :data="
          makeChart(data.history.stock_status, 'status', [['stock', 'Stok']])
        "
      />

      <ChartPanel
        title="Nilai persediaan berdasarkan kategori"
        :data="
          makeChart(data.history.stock_category, 'category', [
            ['value', 'Nilai persediaan'],
          ])
        "
      />

      <ChartPanel
        title="Laba kotor berdasarkan jenis penjualan"
        :data="
          makeChart(data.history.sales_type, 'sales_type', [
            ['profit', 'Laba kotor'],
          ])
        "
      />
    </div>

    <div class="grid grid-cols-1 gap-4 sm:grid-cols-3">
      <StatCard
        label="Kandidat clearance"
        :value="formatNumber(data.overview.clearance_count)"
      />

      <StatCard
        label="Kandidat memenuhi kriteria"
        :value="formatNumber(data.overview.eligible_count)"
      />

      <StatCard
        label="Stok untuk optimasi"
        :value="formatNumber(data.overview.eligible_stock)"
      />
    </div>
  </div>
</template>
