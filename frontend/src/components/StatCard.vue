<script setup>
import AppIcon from "./AppIcon.vue";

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

  icon: {
    type: String,
    default: "",
  },

  tone: {
    type: String,
    default: "neutral",
  },
});
</script>

<template>
  <section class="panel stat-card">
    <div class="flex min-w-0 items-start justify-between gap-2">
      <p
        class="text-[12px] leading-relaxed font-medium text-[#67756c] sm:text-[13px]"
      >
        {{ label }}
      </p>

      <div v-if="icon" class="stat-icon">
        <AppIcon :name="icon" :size="17" />
      </div>
    </div>

    <p
      class="number-value stat-value"
      :class="
        tone === 'positive'
          ? 'text-brand-800'
          : tone === 'warning'
            ? 'text-amber-700'
            : 'text-[#26362c]'
      "
    >
      {{ value }}
    </p>

    <p
      v-if="detail"
      class="mt-2 text-[11px] leading-relaxed text-[#68766e] sm:text-xs"
    >
      {{ detail }}
    </p>
  </section>
</template>
