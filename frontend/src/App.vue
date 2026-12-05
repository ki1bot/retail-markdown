<script setup>
import { computed, onBeforeUnmount, onMounted, ref, shallowRef } from "vue";

import Sidebar from "./components/Sidebar.vue";
import MobileSidebar from "./components/MobileSidebar.vue";
import Header from "./components/Header.vue";
import Notice from "./components/Notice.vue";
import AppIcon from "./components/AppIcon.vue";

import DashboardView from "./views/DashboardView.vue";
import AnalysisView from "./views/AnalysisView.vue";
import OptimizationView from "./views/OptimizationView.vue";
import SimulationView from "./views/SimulationView.vue";

import { useSidebar } from "./composables/useSidebar";
import { getResearch } from "./services/api";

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

const {
  isMobile,
  desktopOpen,
  mobileOpen,
  sidebarOpen,
  toggleSidebar,
  closeMobile,
} = useSidebar();

function validPage(page) {
  return Object.hasOwn(pages, page);
}

function readPage() {
  const page = window.location.hash.slice(1);

  return validPage(page) ? page : "dashboard";
}

const active = ref(readPage());
const data = shallowRef(null);
const loading = ref(true);
const error = ref("");

let requestId = 0;

const currentPage = computed(() => pages[active.value]);

const connected = computed(() => Boolean(data.value) && !error.value);

function syncNavigation() {
  active.value = readPage();

  closeMobile();

  document.title = `${currentPage.value.title} | Retail Markdown`;

  window.scrollTo({
    top: 0,
    behavior: "instant",
  });
}

function navigate(page) {
  if (!validPage(page)) {
    return;
  }

  closeMobile();

  if (window.location.hash !== `#${page}`) {
    window.location.hash = page;
  } else {
    syncNavigation();
  }
}

async function loadResearch() {
  const activeRequest = ++requestId;

  loading.value = true;
  error.value = "";

  try {
    const response = await getResearch();

    if (activeRequest === requestId) {
      data.value = response;
    }
  } catch (exception) {
    if (activeRequest === requestId) {
      error.value = exception.message || "Gagal mengambil data penelitian.";
    }
  } finally {
    if (activeRequest === requestId) {
      loading.value = false;
    }
  }
}

onMounted(() => {
  window.addEventListener("hashchange", syncNavigation);

  if (!validPage(window.location.hash.slice(1))) {
    window.history.replaceState(
      null,
      "",
      `${window.location.pathname}${window.location.search}#dashboard`,
    );
  }

  syncNavigation();
  loadResearch();
});

onBeforeUnmount(() => {
  requestId += 1;

  window.removeEventListener("hashchange", syncNavigation);
});
</script>

<template>
  <div class="app-layout">
    <aside id="desktop-sidebar" v-show="desktopOpen" class="desktop-sidebar">
      <Sidebar :active="active" :connected="connected" @navigate="navigate" />
    </aside>

    <MobileSidebar
      :open="mobileOpen"
      :active="active"
      :connected="connected"
      @close="closeMobile"
      @navigate="navigate"
    />

    <div class="app-content">
      <Header
        :title="currentPage.title"
        :meta="data?.meta"
        :mobile="isMobile"
        :sidebar-open="sidebarOpen"
        @toggle-sidebar="toggleSidebar"
      />

      <main class="workspace" :aria-busy="loading">
        <template v-if="loading && !data">
          <div class="grid grid-cols-2 gap-4 xl:grid-cols-4">
            <div
              v-for="index in 4"
              :key="index"
              class="panel min-w-0 animate-pulse p-4 sm:p-5"
            >
              <div class="h-3 w-3/4 rounded bg-[#edf1ee]"></div>

              <div class="mt-5 h-7 w-full max-w-28 rounded bg-[#edf1ee]"></div>

              <div class="mt-4 h-3 w-1/2 rounded bg-[#edf1ee]"></div>
            </div>
          </div>

          <div class="panel mt-5 animate-pulse p-5" role="status">
            <span class="sr-only"> Memuat data penelitian </span>

            <div class="h-4 w-36 rounded bg-[#edf1ee]"></div>

            <div class="mt-5 h-64 rounded-md bg-[#f5f7f5]"></div>
          </div>
        </template>

        <section v-else-if="error && !data" class="panel p-5 sm:p-6">
          <Notice type="error">
            {{ error }}
          </Notice>

          <button
            type="button"
            class="primary-button mt-5"
            @click="loadResearch"
          >
            <AppIcon name="refresh" :size="17" />

            Muat ulang
          </button>
        </section>

        <template v-else-if="data">
          <Notice v-if="error" type="error" class="mb-5">
            {{ error }}
            Menampilkan data terakhir yang berhasil dimuat.
          </Notice>

          <component
            :is="currentPage.component"
            :key="active"
            :data="data"
            @navigate="navigate"
          />
        </template>
      </main>

      <footer v-if="data" class="app-footer">
        <div class="footer-inner">
          <span> Retail Markdown | Kelompok 2</span>
        </div>
      </footer>
    </div>
  </div>
</template>
