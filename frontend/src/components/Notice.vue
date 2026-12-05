<script setup>
defineProps({
  type: {
    type: String,
    default: "info",
  },
});
</script>

<template>
  <div
    class="rounded-md border px-4 py-3 text-sm leading-relaxed"
    :class="
      type === 'warning'
        ? 'border-amber-200 bg-amber-50 text-amber-800'
        : type === 'error'
          ? 'border-red-200 bg-red-50 text-red-700'
          : 'border-slate-200 bg-white text-slate-600'
    "
  >
    <slot />
  </div>
</template>
