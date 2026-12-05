<script setup>
defineProps({
  label: {
    type: String,
    required: true,
  },

  value: {
    type: [String, Number],
    required: true,
  },

  detail: {
    type: String,
    default: "",
  },
});
</script>

<template>
  <div class="rounded-lg border border-slate-200 bg-white p-5">
    <p class="text-sm text-slate-500">
      {{ label }}
    </p>

    <p class="mt-3 text-2xl font-semibold tracking-tight text-slate-900">
      {{ value }}
    </p>

    <p v-if="detail" class="mt-2 text-xs text-slate-500">
      {{ detail }}
    </p>
  </div>
</template>
