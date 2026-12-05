<script setup>
import { computed } from "vue";

import StatCard from "../components/StatCard.vue";
import ChartGrid from "../components/ChartGrid.vue";
import Notice from "../components/Notice.vue";
import WeeklyPlan from "../components/WeeklyPlan.vue";
import AppIcon from "../components/AppIcon.vue";

import { useSimulation } from "../composables/useSimulation";

import { chartSpec, chartColors } from "../utils/chart";

import { formatNumber, formatPercent } from "../utils/format";

const props = defineProps({
  data: {
    type: Object,
    required: true,
  },
});

const {
  search,
  category,
  store,
  maxDiscount,
  productId,
  loading,
  error,
  result,
  categories,
  stores,
  filteredProducts,
  selectedProduct,
  permittedPrices,
  existingDiscount,
  effectiveDiscountLimit,
  plan,
  totalProfit,
  totalSold,
  remainingStock,
  sellThrough,
  comparison,
  runSimulation,
  resetFilters,
} = useSimulation(props);

const productStats = computed(() => {
  if (!selectedProduct.value) {
    return [];
  }

  const product = selectedProduct.value;

  return [
    {
      label: "Stok awal",
      value: formatNumber(product.stock),
      icon: "box",
    },
    {
      label: "Harga saat ini",
      value: formatNumber(product.price, 2),
      detail: `Harga normal ${formatNumber(product.ref, 2)}`,
      icon: "tag",
    },
    {
      label: "Harga pokok",
      value: formatNumber(product.cost, 2),
      icon: "wallet",
    },
    {
      label: "Elastisitas harga",
      value: formatNumber(product.elasticity, 3),
      detail: product.category,
      icon: "chart",
    },
  ];
});

const resultStats = computed(() => [
  {
    label: "Estimasi unit terjual",
    value: formatNumber(totalSold.value, 2),
    icon: "chart",
  },
  {
    label: "Estimasi sisa stok",
    value: formatNumber(remainingStock.value, 2),
    icon: "box",
  },
  {
    label: "Sell-through rate",
    value: formatPercent(sellThrough.value),
    icon: "target",
  },
  {
    label: "Estimasi laba kotor",
    value: formatNumber(totalProfit.value, 2),
    icon: "wallet",
    tone: "positive",
  },
]);

const charts = computed(() => {
  if (!result.value) {
    return [];
  }

  return [
    chartSpec(
      "Rekomendasi diskon",
      plan.value,
      "week_label",
      [["discount", "Diskon"]],
      {
        type: "line",
        unit: "%",
      },
    ),

    chartSpec(
      "Harga jual dan harga pokok",
      plan.value,
      "week_label",
      [
        ["price", "Harga jual", chartColors.green],
        ["cost", "Harga pokok", chartColors.gray],
      ],
      {
        type: "line",
      },
    ),

    chartSpec(
      "Estimasi permintaan dan penjualan",
      plan.value,
      "week_label",
      [
        ["demand", "Permintaan", chartColors.blue],
        ["sold", "Unit terjual", chartColors.green],
      ],
      {
        digits: 4,
      },
    ),

    chartSpec(
      "Perubahan persediaan",
      plan.value,
      "week_label",
      [
        ["beginning", "Stok awal", chartColors.gray],
        ["remaining", "Stok tersisa", chartColors.green],
      ],
      {
        type: "line",
        digits: 4,
      },
    ),

    chartSpec(
      "Estimasi laba kotor mingguan",
      plan.value,
      "week_label",
      [["profit", "Laba kotor"]],
      {
        fullWidth: true,
      },
    ),

    chartSpec(
      "Perbandingan laba antarstrategi",
      comparison.value,
      "label",
      [["profit", "Laba kotor"]],
      {
        horizontal: true,
      },
    ),

    chartSpec(
      "Perbandingan sisa stok antarstrategi",
      comparison.value,
      "label",
      [["remaining", "Sisa stok", chartColors.amber]],
      {
        horizontal: true,
        digits: 4,
      },
    ),
  ];
});
</script>

<template>
  <div class="space-y-6">
    <section class="panel p-5 sm:p-6">
      <div class="flex items-center justify-between gap-4">
        <h3 class="text-base font-semibold text-slate-800">
          Parameter simulasi
        </h3>

        <button type="button" class="secondary-button" @click="resetFilters">
          <AppIcon name="refresh" :size="15" />
          Reset
        </button>
      </div>

      <form class="mt-6 space-y-6" @submit.prevent="runSimulation">
        <div class="grid grid-cols-1 gap-4 md:grid-cols-3">
          <label class="block">
            <span class="text-xs font-medium text-slate-600">
              Cari produk
            </span>

            <div class="relative mt-2">
              <AppIcon
                name="search"
                :size="17"
                class="pointer-events-none absolute top-3.5 left-3 text-slate-400"
              />

              <input
                v-model="search"
                type="search"
                placeholder="SKU atau toko"
                class="field pl-10"
              />
            </div>
          </label>

          <label class="block">
            <span class="text-xs font-medium text-slate-600"> Kategori </span>

            <select v-model="category" class="field mt-2">
              <option value="">Semua kategori</option>

              <option v-for="item in categories" :key="item" :value="item">
                {{ item }}
              </option>
            </select>
          </label>

          <label class="block">
            <span class="text-xs font-medium text-slate-600"> Toko </span>

            <select v-model="store" class="field mt-2">
              <option value="">Semua toko</option>

              <option v-for="item in stores" :key="item" :value="item">
                {{ item }}
              </option>
            </select>
          </label>
        </div>

        <label class="block">
          <span class="text-xs font-medium text-slate-600">
            Produk
            <span class="ml-1 font-normal text-slate-400">
              ({{ filteredProducts.length }})
            </span>
          </span>

          <select
            v-model="productId"
            class="field mt-2"
            :disabled="filteredProducts.length === 0"
          >
            <option v-if="filteredProducts.length === 0" value="">
              Produk tidak ditemukan
            </option>

            <option
              v-for="product in filteredProducts"
              :key="product.id"
              :value="product.id"
            >
              {{ product.sku }} | {{ product.store }} |
              {{ product.category }}
            </option>
          </select>
        </label>

        <div class="rounded-lg border border-gray-200 bg-slate-50 p-5">
          <div class="flex items-center justify-between gap-4">
            <label
              for="maximum-discount"
              class="text-sm font-medium text-slate-700"
            >
              Batas maksimum diskon total
            </label>

            <span class="number-value text-xl font-semibold text-brand-800">
              {{ maxDiscount }}%
            </span>
          </div>

          <input
            id="maximum-discount"
            v-model.number="maxDiscount"
            type="range"
            min="0"
            max="80"
            step="5"
            class="mt-5 w-full accent-brand-800"
          />

          <div class="mt-2 flex justify-between text-xs text-slate-400">
            <span>0%</span>
            <span>20%</span>
            <span>40%</span>
            <span>60%</span>
            <span>80%</span>
          </div>

          <div
            v-if="selectedProduct"
            class="mt-5 grid grid-cols-2 gap-4 border-t border-gray-200 pt-4 sm:grid-cols-3"
          >
            <div>
              <p class="text-xs text-slate-500">Diskon saat ini</p>

              <p class="number-value mt-1 font-semibold text-slate-700">
                {{ formatPercent(existingDiscount) }}
              </p>
            </div>

            <div>
              <p class="text-xs text-slate-500">Batas diskon efektif</p>

              <p class="number-value mt-1 font-semibold text-slate-700">
                {{ formatPercent(effectiveDiscountLimit) }}
              </p>
            </div>

            <div>
              <p class="text-xs text-slate-500">Pilihan harga</p>

              <p class="number-value mt-1 font-semibold text-slate-700">
                {{ permittedPrices.length }}
              </p>
            </div>
          </div>
        </div>

        <Notice
          v-if="selectedProduct && permittedPrices.length <= 1"
          type="warning"
        >
          Tidak ada ruang penurunan harga tambahan pada batasan harga yang
          digunakan.
        </Notice>

        <Notice
          v-else-if="selectedProduct && existingDiscount > maxDiscount"
          type="info"
        >
          Diskon yang sudah berlaku dipertahankan karena harga tidak boleh
          dinaikkan selama clearance.
        </Notice>

        <div class="flex flex-wrap items-center justify-between gap-4">
          <span class="text-xs text-slate-400">
            Horizon optimasi: 4 minggu
          </span>

          <button
            type="submit"
            class="primary-button w-full sm:w-auto"
            :disabled="loading || !selectedProduct"
          >
            <AppIcon
              :name="loading ? 'refresh' : 'sliders'"
              :size="17"
              :class="{ 'animate-spin': loading }"
            />

            {{ loading ? "Memproses..." : "Jalankan simulasi" }}
          </button>
        </div>
      </form>
    </section>

    <div v-if="selectedProduct" class="grid grid-cols-2 gap-4 xl:grid-cols-4">
      <StatCard v-for="stat in productStats" :key="stat.label" v-bind="stat" />
    </div>

    <Notice v-if="error" type="error">
      {{ error }}
    </Notice>

    <div
      v-if="loading"
      class="panel flex items-center justify-center gap-3 py-12 text-sm text-slate-500"
      role="status"
    >
      <AppIcon name="refresh" class="animate-spin" :size="20" />
      Menghitung optimasi diskon...
    </div>

    <template v-if="result">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <h3 class="text-base font-semibold text-slate-800">Hasil simulasi</h3>

        <span class="text-xs text-slate-500">
          {{ result.product.sku }} · {{ result.product.store }}
        </span>
      </div>

      <Notice :type="result.feasible ? 'success' : 'warning'">
        {{
          result.feasible
            ? "Target penghabisan stok diperkirakan layak."
            : "Target penghabisan stok dalam empat minggu belum dapat dipenuhi."
        }}

        {{ formatNumber(result.scenario_count) }} kombinasi harga diuji.
      </Notice>

      <div class="grid grid-cols-2 gap-4 xl:grid-cols-4">
        <StatCard v-for="stat in resultStats" :key="stat.label" v-bind="stat" />
      </div>

      <WeeklyPlan :rows="plan" show-price />

      <ChartGrid :items="charts" />
    </template>

    <section
      v-else-if="!loading && !error"
      class="panel flex flex-col items-center justify-center px-5 py-14 text-center"
    >
      <div
        class="flex h-12 w-12 items-center justify-center rounded-xl bg-slate-100 text-slate-500"
      >
        <AppIcon name="chart" :size="24" />
      </div>

      <h3 class="mt-4 text-sm font-semibold text-slate-700">
        Belum ada hasil simulasi
      </h3>

      <p class="mt-2 text-xs text-slate-400">
        Pilih produk dan jalankan simulasi.
      </p>
    </section>
  </div>
</template>
