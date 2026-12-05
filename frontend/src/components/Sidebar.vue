<script setup>
import AppIcon from "./AppIcon.vue";

defineProps({
  active: {
    type: String,
    required: true,
  },

  connected: {
    type: Boolean,
    default: false,
  },

  mobile: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(["navigate", "close"]);

const menus = [
  {
    id: "dashboard",
    label: "Dashboard",
    icon: "dashboard",
  },
  {
    id: "analysis",
    label: "Analisis Model",
    icon: "chart",
  },
  {
    id: "optimization",
    label: "Optimasi Diskon",
    icon: "tag",
  },
  {
    id: "simulation",
    label: "Simulasi Produk",
    icon: "sliders",
  },
];

function navigate(page) {
  emit("navigate", page);
}
</script>

<template>
  <div class="sidebar-content">
    <div class="sidebar-brand">
      <button
        type="button"
        class="flex min-w-0 items-center gap-3 text-left"
        @click="navigate('dashboard')"
      >
        <div class="sidebar-logo">
          <AppIcon name="logo" :size="21" />
        </div>

        <div class="min-w-0">
          <p class="text-[14px] font-semibold tracking-tight text-white">
            Retail Markdown
          </p>

          <p class="mt-1 text-[11px] text-[#a5b9ac]">Kelompok 2</p>
        </div>
      </button>

      <button
        v-if="mobile"
        type="button"
        class="sidebar-close"
        aria-label="Tutup sidebar"
        autofocus
        @click="emit('close')"
      >
        <AppIcon name="close" :size="20" />
      </button>
    </div>

    <nav class="sidebar-navigation" aria-label="Navigasi utama">
      <button
        v-for="menu in menus"
        :key="menu.id"
        type="button"
        class="sidebar-link"
        :class="{ 'is-active': active === menu.id }"
        :aria-current="active === menu.id ? 'page' : undefined"
        @click="navigate(menu.id)"
      >
        <AppIcon :name="menu.icon" :size="19" />

        <span class="flex-1">
          {{ menu.label }}
        </span>

        <AppIcon
          v-if="active === menu.id"
          name="chevronRight"
          :size="14"
          class="text-[#b6cdbd]"
        />
      </button>
    </nav>

    <div class="sidebar-footer">
      <p class="mt-3 text-[11px] text-[#9eafa4]">Pengantar Sains Data</p>
    </div>
  </div>
</template>
