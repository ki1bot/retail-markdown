<script setup>
import { computed } from "vue";
import AppIcon from "./AppIcon.vue";

const props = defineProps({
  type: {
    type: String,
    default: "info",
  },
});

const styles = computed(() => {
  if (props.type === "warning") {
    return "border-amber-200 bg-amber-50 text-amber-800";
  }

  if (props.type === "error") {
    return "border-red-200 bg-red-50 text-red-700";
  }

  if (props.type === "success") {
    return "border-brand-200 bg-brand-50 text-brand-800";
  }

  return "border-slate-200 bg-white text-slate-600";
});

const icon = computed(() => {
  if (props.type === "warning" || props.type === "error") {
    return "alert";
  }

  return props.type === "success" ? "check" : "info";
});
</script>

<template>
  <div
    class="flex items-start gap-3 rounded-lg border px-4 py-3 text-[13px] leading-relaxed"
    :class="styles"
    :role="type === 'error' ? 'alert' : 'status'"
  >
    <AppIcon :name="icon" :size="18" class="mt-0.5" />

    <div class="min-w-0">
      <slot />
    </div>
  </div>
</template>
