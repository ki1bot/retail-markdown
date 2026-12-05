<script setup>
import { computed, onMounted, ref } from "vue";

import Sidebar from "./components/Sidebar.vue";
import Header from "./components/Header.vue";
import Notice from "./components/Notice.vue";

import DashboardView from "./views/DashboardView.vue";
import AnalysisView from "./views/AnalysisView.vue";
import OptimizationView from "./views/OptimizationView.vue";
import SimulationView from "./views/SimulationView.vue";

import { getResearch } from "./services/api";

const active = ref("dashboard");

const data = ref(null);

const loading = ref(true);

const error = ref("");

const pages = {
  dashboard: {
    title: "Dashboard",
    component: DashboardView,
  },

  analysis: {
    title: "Analisis Model",
    component: AnalysisView,
  },

  optimization: {
    title: "Optimasi Diskon",
    component: OptimizationView,
  },

  simulation: {
    title: "Simulasi Produk",
    component: SimulationView,
  },
};

const currentPage = computed(() => pages[active.value]);

function navigate(page) {
  if (pages[page]) {
    active.value = page;
  }
}

async function loadResearch() {
  loading.value = true;

  error.value = "";

  try {
    data.value = await getResearch();
  } catch (exception) {
    error.value = exception.message;
  } finally {
    loading.value = false;
  }
}

onMounted(loadResearch);
</script>

<template>
  <div class="min-h-screen bg-slate-50 lg:flex">
    <Sidebar :active="active" @navigate="navigate" />

    <div class="min-w-0 flex-1">
      <Header :title="currentPage.title" :meta="data?.meta" />

      <main class="mx-auto max-w-[1600px] p-4 sm:p-6 lg:p-8">
        <div
          v-if="loading"
          class="rounded-lg border border-slate-200 bg-white p-8 text-center text-sm text-slate-500"
        >
          Memuat data penelitian...
        </div>

        <div v-else-if="error" class="space-y-4">
          <Notice type="warning">
            {{ error }}
          </Notice>

          <button
            type="button"
            class="rounded-md bg-brand-700 px-4 py-2 text-sm text-white"
            @click="loadResearch"
          >
            Muat ulang data
          </button>
        </div>

        <component :is="currentPage.component" v-else-if="data" :data="data" />
      </main>

      <footer
        v-if="data"
        class="px-6 pb-6 text-xs leading-relaxed text-slate-500 lg:px-8"
      >
        Retail Markdown · Kelompok 2 ·

        <a
          href="https://doi.org/10.17632/27x8mjm8k4.1"
          target="_blank"
          rel="noopener noreferrer"
          class="hover:underline"
        >
          Mendeley Data
        </a>

        <span class="ml-1"> · Prototipe penelitian </span>
      </footer>
    </div>
  </div>
</template>
