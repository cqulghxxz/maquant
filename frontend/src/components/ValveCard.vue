<template>
  <el-card shadow="hover" class="valve-card">
    <template #header>
      <span :style="{ color: headerColor, fontWeight: 'bold' }">{{ title }}</span>
    </template>
    <div class="valve-content">
      <p><strong>触发条件：</strong></p>
      <ul>
        <li v-for="(condition, idx) in conditions" :key="idx">{{ condition }}</li>
      </ul>
      <p><strong>规定动作：</strong></p>
      <p :style="{ color: actionColor }">{{ action }}</p>
      <el-button
        v-if="triggered"
        :type="buttonType"
        size="small"
        @click="$emit('execute')"
      >
        {{ buttonText }}
      </el-button>
    </div>
  </el-card>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  title: string
  headerColor?: string
  conditions: string[]
  action: string
  actionColor?: string
  triggered?: boolean
  buttonText?: string
  buttonType?: 'danger' | 'warning' | 'success'
}

const props = withDefaults(defineProps<Props>(), {
  headerColor: '#ff4d4f',
  actionColor: '#ff4d4f',
  triggered: false,
  buttonText: '执行',
  buttonType: 'danger'
})

defineEmits(['execute'])
</script>

<style scoped lang="scss">
.valve-card {
  .valve-content {
    ul {
      margin: 10px 0;
      padding-left: 20px;
      
      li {
        margin-bottom: 5px;
        font-size: 12px;
      }
    }
  }
}
</style>
