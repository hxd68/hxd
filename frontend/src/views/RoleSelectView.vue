<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { User, Avatar, UserFilled, ArrowRight } from '@element-plus/icons-vue'

const router = useRouter()
const selectedRole = ref('')

const roleOptions = [
  {
    value: 'student',
    title: '学生',
    description: '查看个人信息、课程成绩、班级通知',
    icon: User,
    color: 'from-blue-500 to-cyan-600',
    features: ['个人信息', '课程成绩', '班级通知', '选课系统']
  },
  {
    value: 'teacher',
    title: '教师',
    description: '管理班级学生、录入成绩、发布通知',
    icon: Avatar,
    color: 'from-green-500 to-emerald-600',
    features: ['学生管理', '成绩录入', '课程管理', '发布通知']
  },
  {
    value: 'admin',
    title: '管理员',
    description: '系统管理、用户管理、数据统计、系统设置',
    icon: UserFilled,
    color: 'from-purple-500 to-pink-600',
    features: ['用户管理', '系统设置', '数据统计', '权限管理']
  }
]

const handleRoleSelect = (role: string) => {
  selectedRole.value = role
  // 跳转到对应的登录页面
  router.push(`/login/${role}`)
}
</script>

<template>
  <div class="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
    <!-- 顶部导航 -->
    <header class="bg-white shadow-sm border-b border-gray-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          <div class="flex items-center space-x-3">
            <div class="w-8 h-8 bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg flex items-center justify-center">
              <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.746 0 3.332.477 4.5 1.253v13C19.832 18.477 18.246 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"></path>
              </svg>
            </div>
            <h1 class="text-xl font-bold text-gray-900">学生信息管理系统</h1>
          </div>
          <div class="text-sm text-gray-500">
            请选择您的身份角色
          </div>
        </div>
      </div>
    </header>

    <!-- 主要内容 -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <!-- 欢迎信息 -->
      <div class="text-center mb-12">
        <h2 class="text-4xl font-bold text-gray-900 mb-4">
          欢迎使用学生信息管理系统
        </h2>
        <p class="text-xl text-gray-600 max-w-2xl mx-auto">
          请根据您的身份选择对应的登录入口，系统将为您提供个性化的功能和服务
        </p>
      </div>

      <!-- 角色选择卡片 -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
        <div
          v-for="role in roleOptions"
          :key="role.value"
          class="group relative bg-white rounded-2xl shadow-lg hover:shadow-2xl transition-all duration-300 cursor-pointer transform hover:-translate-y-2"
          @click="handleRoleSelect(role.value)"
        >
          <!-- 顶部渐变装饰 -->
          <div :class="`h-2 bg-gradient-to-r ${role.color} rounded-t-2xl`"></div>

          <div class="p-8">
            <!-- 图标 -->
            <div class="flex items-center justify-center mb-6">
              <div :class="`w-16 h-16 bg-gradient-to-r ${role.color} rounded-full flex items-center justify-center transform group-hover:scale-110 transition-transform duration-300`">
                <component :is="role.icon" class="w-8 h-8 text-white" />
              </div>
            </div>

            <!-- 标题和描述 -->
            <h3 class="text-2xl font-bold text-gray-900 text-center mb-3">
              {{ role.title }}
            </h3>
            <p class="text-gray-600 text-center mb-6">
              {{ role.description }}
            </p>

            <!-- 功能特性 -->
            <div class="space-y-2 mb-6">
              <div
                v-for="feature in role.features"
                :key="feature"
                class="flex items-center text-sm text-gray-600"
              >
                <svg class="w-4 h-4 mr-2 text-green-500" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path>
                </svg>
                {{ feature }}
              </div>
            </div>

            <!-- 选择按钮 -->
            <div class="flex items-center justify-center text-blue-600 font-semibold group-hover:text-blue-700 transition-colors">
              选择此身份
              <ArrowRight class="w-4 h-4 ml-2 transform group-hover:translate-x-1 transition-transform" />
            </div>
          </div>

          <!-- 悬停效果边框 -->
          <div :class="`absolute inset-0 border-2 border-transparent rounded-2xl group-hover:border-blue-200 transition-colors duration-300`"></div>
        </div>
      </div>

      <!-- 底部信息 -->
      <div class="text-center text-gray-500 text-sm">
        <p>如需帮助，请联系系统管理员 | 产品 by 郝晓东</p>
      </div>
    </main>
  </div>
</template>

<style scoped>
/* 自定义动画 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.group {
  animation: fadeInUp 0.6s ease-out;
}

.group:nth-child(1) { animation-delay: 0.1s; }
.group:nth-child(2) { animation-delay: 0.2s; }
.group:nth-child(3) { animation-delay: 0.3s; }
</style>
