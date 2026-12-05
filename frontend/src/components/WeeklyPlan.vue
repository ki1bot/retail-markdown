<script setup>
import { computed } from "vue";

import { formatNumber, formatPercent } from "../utils/format";

const props = defineProps({
  rows: {
    type: Array,
    required: true,
  },

  showPrice: {
    type: Boolean,
    default: false,
  },
});

const columns = computed(() => {
  const result = [
    {
      key: "discount",
      label: "Diskon",
      percent: true,
      emphasized: true,
    },
  ];

  if (props.showPrice) {
    result.push({
      key: "price",
      label: "Harga jual",
    });
  }

  result.push(
    {
      key: "beginning",
      label: "Stok awal",
    },
    {
      key: "sold",
      label: "Est. terjual",
    },
    {
      key: "remaining",
      label: "Sisa stok",
    },
    {
      key: "profit",
      label: "Laba kotor",
      emphasized: true,
    },
  );

  return result;
});

function formatValue(row, column) {
  if (column.percent) {
    return formatPercent(row[column.key]);
  }

  return formatNumber(row[column.key], 2);
}
</script>

<template>
  <section class="panel overflow-hidden">
    <div
      class="flex items-center justify-between gap-4 border-b border-[#e8ede9] px-5 py-4"
    >
      <h3 class="text-sm font-semibold text-[#27362d]">Rencana mingguan</h3>

      <span class="text-xs text-[#68756d]"> {{ rows.length }} minggu </span>
    </div>

    <template v-if="rows.length > 0">
      <div
        class="weekly-table-wrapper"
        tabindex="0"
        aria-label="Tabel rencana mingguan"
      >
        <table class="weekly-table number-value">
          <thead>
            <tr>
              <th scope="col">Periode</th>

              <th v-for="column in columns" :key="column.key" scope="col">
                {{ column.label }}
              </th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="row in rows" :key="row.week">
              <td class="font-medium">Minggu {{ row.week }}</td>

              <td v-for="column in columns" :key="column.key">
                <span
                  :class="{
                    'font-semibold text-brand-800': column.emphasized,
                  }"
                >
                  {{ formatValue(row, column) }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="weekly-mobile-list">
        <article v-for="row in rows" :key="row.week" class="weekly-mobile-card">
          <div
            class="flex items-center justify-between gap-3 border-b border-[#edf0ee] pb-3"
          >
            <h4 class="text-sm font-semibold text-[#304237]">
              Minggu {{ row.week }}
            </h4>

            <span
              class="number-value rounded-md bg-brand-50 px-2.5 py-1 text-xs font-semibold text-brand-800"
            >
              {{ formatPercent(row.discount) }}
            </span>
          </div>

          <dl class="mt-4 grid grid-cols-2 gap-x-4 gap-y-4">
            <div
              v-for="column in columns.filter(
                (item) => item.key !== 'discount',
              )"
              :key="column.key"
              class="min-w-0"
            >
              <dt class="text-[11px] text-[#68766e]">
                {{ column.label }}
              </dt>

              <dd
                class="number-value mt-1 text-sm font-medium break-words"
                :class="column.emphasized ? 'text-brand-800' : 'text-[#304237]'"
              >
                {{ formatValue(row, column) }}
              </dd>
            </div>
          </dl>
        </article>
      </div>
    </template>

    <div v-else class="px-5 py-10 text-center text-sm text-[#68756d]">
      Rencana mingguan belum tersedia.
    </div>

    <div class="border-t border-[#e8ede9] px-5 py-3 text-[11px] text-[#68756d]">
      Penjualan dan stok mendatang merupakan estimasi model.
    </div>
  </section>
</template>
