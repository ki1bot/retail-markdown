<script setup>
defineProps({
  active: {
    type: String,
    required: true,
  },
});

defineEmits(["navigate"]);

const menus = [
  {
    id: "dashboard",
    label: "Dashboard",
  },
  {
    id: "analysis",
    label: "Analisis Model",
  },
  {
    id: "optimization",
    label: "Optimasi Diskon",
  },
  {
    id: "simulation",
    label: "Simulasi Produk",
  },
];
</script>

<template>
  <aside
    class="flex flex-col border-b border-slate-200 bg-white lg:sticky lg:top-0 lg:h-screen lg:w-60 lg:shrink-0 lg:border-r lg:border-b-0"
  >
    <div class="px-6 py-6">
      <h1 class="text-lg font-bold text-slate-900">Retail Markdown</h1>

      <p class="mt-1 text-xs text-slate-500">Pengantar Sains Data</p>
    </div>

    <nav class="flex gap-1 overflow-x-auto px-4 pb-4 lg:flex-col">
      <button
        v-for="menu in menus"
        :key="menu.id"
        type="button"
        class="whitespace-nowrap rounded-md px-4 py-3 text-left text-sm font-medium transition-colors"
        :class="
          active === menu.id
            ? 'bg-brand-50 text-brand-800'
            : 'text-slate-600 hover:bg-slate-100'
        "
        :aria-current="active === menu.id ? 'page' : undefined"
        @click="$emit('navigate', menu.id)"
      >
        {{ menu.label }}
      </button>
    </nav>

    <div
      class="mt-auto hidden border-t border-slate-200 px-6 py-5 text-xs text-slate-500 lg:block"
    >
      Kelompok 2

      <p class="mt-1">Dynamic Markdown Optimization</p>
    </div>
  </aside>
</template>
