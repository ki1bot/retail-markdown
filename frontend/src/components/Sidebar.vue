<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from "vue";

import AppIcon from "./AppIcon.vue";

const props = defineProps({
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

  open: {
    type: Boolean,
    default: true,
  },
});

const emit = defineEmits(["navigate", "close"]);

const root = ref(null);
const visible = ref(false);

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

let closeTimer = null;
let animationFrame = null;

function clearPending() {
  if (closeTimer !== null) {
    clearTimeout(closeTimer);
    closeTimer = null;
  }

  if (animationFrame !== null) {
    cancelAnimationFrame(animationFrame);
    animationFrame = null;
  }
}

function getDuration() {
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    return 0;
  }

  const duration = getComputedStyle(document.documentElement)
    .getPropertyValue("--sidebar-duration")
    .trim();

  if (duration.endsWith("ms")) {
    return Number.parseFloat(duration) || 0;
  }

  if (duration.endsWith("s")) {
    return (Number.parseFloat(duration) || 0) * 1000;
  }

  return 280;
}

function requestClose() {
  if (props.mobile && props.open) {
    emit("close");
  }
}

function syncDrawer() {
  clearPending();

  if (!props.mobile) {
    visible.value = false;
    return;
  }

  const dialog = root.value;

  if (!(dialog instanceof HTMLDialogElement)) {
    return;
  }

  if (props.open) {
    if (dialog.open) {
      visible.value = true;
      return;
    }

    visible.value = false;

    dialog.showModal();

    animationFrame = requestAnimationFrame(() => {
      animationFrame = requestAnimationFrame(() => {
        if (
          props.mobile &&
          props.open &&
          root.value === dialog &&
          dialog.open
        ) {
          visible.value = true;
        }

        animationFrame = null;
      });
    });

    return;
  }

  visible.value = false;

  if (!dialog.open) {
    return;
  }

  const duration = getDuration();

  if (duration === 0) {
    dialog.close();
    return;
  }

  closeTimer = setTimeout(() => {
    if (props.mobile && !props.open && root.value === dialog && dialog.open) {
      dialog.close();
    }

    closeTimer = null;
  }, duration);
}

function handleNativeClose() {
  if (props.mobile && props.open && !root.value?.open) {
    emit("close");
  }
}

function navigate(page) {
  if (props.mobile) {
    requestClose();
  }

  emit("navigate", page);
}

watch(() => [props.mobile, props.open], syncDrawer, {
  flush: "post",
});

onMounted(syncDrawer);

onBeforeUnmount(() => {
  clearPending();

  if (root.value instanceof HTMLDialogElement && root.value.open) {
    root.value.close();
  }
});
</script>

<template>
  <component
    :is="mobile ? 'dialog' : 'aside'"
    :id="mobile ? 'mobile-sidebar' : 'desktop-sidebar'"
    :key="mobile ? 'mobile' : 'desktop'"
    ref="root"
    :class="[
      mobile ? 'mobile-drawer' : 'desktop-sidebar',
      {
        'is-visible': mobile && visible,
        'is-closed': !mobile && !open,
      },
    ]"
    :inert="!mobile && !open"
    :aria-hidden="!mobile && !open ? 'true' : undefined"
    aria-label="Menu navigasi"
    @click.self="requestClose"
    @cancel.prevent="requestClose"
    @close="handleNativeClose"
  >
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
            <p
              class="text-[14px] font-semibold tracking-tight whitespace-nowrap text-white"
            >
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
          @click="requestClose"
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
          :class="{
            'is-active': active === menu.id,
          }"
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
    </div>
  </component>
</template>
