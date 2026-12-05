<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from "vue";

import Sidebar from "./Sidebar.vue";

const props = defineProps({
  open: {
    type: Boolean,
    default: false,
  },

  active: {
    type: String,
    required: true,
  },

  connected: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(["close", "navigate"]);

const dialog = ref(null);

function syncDialog() {
  if (!dialog.value) {
    return;
  }

  if (props.open && !dialog.value.open) {
    dialog.value.showModal();
  } else if (!props.open && dialog.value.open) {
    dialog.value.close();
  }
}

function handleNativeClose() {
  if (props.open && !dialog.value?.open) {
    emit("close");
  }
}

function navigate(page) {
  emit("close");
  emit("navigate", page);
}

watch(() => props.open, syncDialog, {
  flush: "post",
});

onMounted(syncDialog);

onBeforeUnmount(() => {
  if (dialog.value?.open) {
    dialog.value.close();
  }
});
</script>

<template>
  <dialog
    id="mobile-sidebar"
    ref="dialog"
    class="mobile-drawer"
    aria-label="Menu navigasi"
    @click.self="emit('close')"
    @cancel.prevent="emit('close')"
    @close="handleNativeClose"
  >
    <Sidebar
      :active="active"
      :connected="connected"
      mobile
      @navigate="navigate"
      @close="emit('close')"
    />
  </dialog>
</template>
