<script setup>
import AppIcon from "./AppIcon.vue";
import { formatDate } from "../utils/format";

defineProps({
  title: {
    type: String,
    required: true,
  },

  meta: {
    type: Object,
    default: null,
  },

  mobile: {
    type: Boolean,
    default: false,
  },

  sidebarOpen: {
    type: Boolean,
    default: true,
  },
});

defineEmits(["toggle-sidebar"]);
</script>

<template>
  <header class="app-header">
    <div class="header-inner">
      <div class="flex min-w-0 items-center gap-3">
        <button
          type="button"
          class="header-toggle"
          :aria-label="sidebarOpen ? 'Tutup sidebar' : 'Buka sidebar'"
          :title="sidebarOpen ? 'Tutup sidebar' : 'Buka sidebar'"
          :aria-expanded="sidebarOpen"
          :aria-controls="mobile ? 'mobile-sidebar' : 'desktop-sidebar'"
          @click="$emit('toggle-sidebar')"
        >
          <AppIcon
            :name="mobile ? 'menu' : sidebarOpen ? 'sidebarClose' : 'sidebar'"
            :size="21"
          />
        </button>

        <div class="min-w-0">
          <h1
            class="text-lg font-semibold tracking-tight text-[#24332a] sm:text-xl"
          >
            {{ title }}
          </h1>
        </div>
      </div>

      <div v-if="meta" class="header-period">
        <AppIcon name="calendar" :size="16" />

        <span>
          {{ formatDate(meta.start) }}
          –
          {{ formatDate(meta.end) }}
        </span>
      </div>
    </div>
  </header>
</template>
