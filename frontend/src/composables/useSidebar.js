import { computed, onBeforeUnmount, onMounted, ref, watch } from "vue";

const STORAGE_KEY = "retail-markdown-sidebar";
const DESKTOP_QUERY = "(min-width: 1024px)";

function readPreference() {
  try {
    return localStorage.getItem(STORAGE_KEY) !== "closed";
  } catch {
    return true;
  }
}

export function useSidebar() {
  const mediaQuery = window.matchMedia(DESKTOP_QUERY);

  const isMobile = ref(!mediaQuery.matches);
  const desktopOpen = ref(readPreference());
  const mobileOpen = ref(false);

  const sidebarOpen = computed(() =>
    isMobile.value ? mobileOpen.value : desktopOpen.value,
  );

  function closeMobile() {
    mobileOpen.value = false;
  }

  function toggleSidebar() {
    if (isMobile.value) {
      mobileOpen.value = !mobileOpen.value;
    } else {
      desktopOpen.value = !desktopOpen.value;
    }
  }

  function handleResize(event) {
    isMobile.value = !event.matches;
    mobileOpen.value = false;
  }

  watch(desktopOpen, (value) => {
    try {
      localStorage.setItem(STORAGE_KEY, value ? "open" : "closed");
    } catch {
      return;
    }
  });

  onMounted(() => {
    mediaQuery.addEventListener("change", handleResize);
    handleResize(mediaQuery);
  });

  onBeforeUnmount(() => {
    mediaQuery.removeEventListener("change", handleResize);
  });

  return {
    isMobile,
    desktopOpen,
    mobileOpen,
    sidebarOpen,
    toggleSidebar,
    closeMobile,
  };
}
