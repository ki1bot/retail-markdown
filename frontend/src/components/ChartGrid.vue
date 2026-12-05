<script setup>
import ChartPanel from "./ChartPanel.vue";

defineProps({
  items: {
    type: Array,
    required: true,
  },
});
</script>

<template>
  <div class="chart-grid">
    <ChartPanel
      v-for="item in items"
      :key="item.title"
      :title="item.title"
      :data="item.data"
      :type="item.type || 'bar'"
      :horizontal="item.horizontal || false"
      :description="item.description || ''"
      :unit="item.unit || ''"
      :digits="item.digits ?? 2"
      :height="item.height || 285"
      :max-value="item.maxValue"
      :class="{
        'chart-full': item.fullWidth,
      }"
    />
  </div>
</template>
