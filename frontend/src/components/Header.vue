<script setup>
import { formatDate } from "../utils/format";

defineProps({
  title: String,
  meta: Object,
});
</script>

<template>
  <header
    class="flex flex-wrap items-center justify-between gap-4 border-b border-slate-200 bg-white px-6 py-5 lg:px-8"
  >
    <h2 class="text-xl font-semibold text-slate-900">
      {{ title }}
    </h2>

    <div v-if="meta" class="text-sm text-slate-500">
      {{ formatDate(meta.start) }}
      –
      {{ formatDate(meta.end) }}
    </div>
  </header>
</template>
