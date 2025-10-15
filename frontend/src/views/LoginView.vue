<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, Lock, Avatar, UserFilled, ArrowLeft } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()

const username = ref('')
const password = ref('')
const userRole = ref('student')
const errorMessage = ref('')
const loading = ref(false)

// 从路由参数获取角色
const props = defineProps<{
  role?: string
}>()

// 身份选项
const roleOptions = [
  { value: 'student', label: '学生', icon: User },
  { value: 'teacher', label: '教师', icon: Avatar },
  { value: 'admin', label: '管理员', icon: UserFilled }
]

// 获取角色显示名称
const getRoleTitle = (role: string) => {
  switch (role) {
    case 'admin': return '管理员'
    case 'teacher': return '教师'
    case 'student': return '学生'
    default: return '用户'
  }
}

// 获取角色对应的默认账号
const getDefaultAccount = (role: string) => {
  switch (role) {
    case 'admin': return { username: 'admin', password: 'admin123' }
    case 'teacher': return { username: 'teacher', password: 'teacher123' }
    case 'student': return { username: 'student', password: 'student123' }
    default: return { username: '', password: '' }
  }
}

const handleLogin = async () => {
  if (!username.value || !password.value) {
    errorMessage.value = '请输入账号和密码'
    ElMessage.error('请输入账号和密码')
    return
  }

  loading.value = true
  errorMessage.value = ''

  // 模拟登录延迟
  await new Promise(resolve => setTimeout(resolve, 1000))

  // 根据不同身份进行登录验证
  let loginSuccess = false
  let roleText = getRoleTitle(userRole.value)

  switch (userRole.value) {
    case 'admin':
      if (username.value === 'admin' && password.value === 'admin123') {
        loginSuccess = true
      }
      break
    case 'teacher':
      if (username.value === 'teacher' && password.value === 'teacher123') {
        loginSuccess = true
      }
      break
    case 'student':
      if (username.value === 'student' && password.value === 'student123') {
        loginSuccess = true
      }
      break
  }

  loading.value = false

  if (loginSuccess) {
    ElMessage.success(`${roleText}登录成功！`)

    // 存储登录状态（简单实现）
    localStorage.setItem('userRole', userRole.value)
    localStorage.setItem('isLoggedIn', 'true')

    // 跳转到对应的仪表板
    switch (userRole.value) {
      case 'admin':
        router.push('/admin/dashboard')
        break
      case 'teacher':
        router.push('/teacher/dashboard')
        break
      case 'student':
        router.push('/student/dashboard')
        break
    }
  } else {
    errorMessage.value = '账号或密码错误'
    ElMessage.error('账号或密码错误')
  }
}

const handleBackToRoleSelect = () => {
  router.push('/role-select')
}

const handleQuickLogin = (role: string) => {
  const account = getDefaultAccount(role)
  username.value = account.username
  password.value = account.password
  userRole.value = role
  handleLogin()
}

// 组件挂载时设置角色
onMounted(() => {
  if (props.role && ['admin', 'teacher', 'student'].includes(props.role)) {
    userRole.value = props.role
    const account = getDefaultAccount(props.role)
    username.value = account.username
    password.value = account.password
  }
})
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-500 via-purple-500 to-pink-500">
    <!-- 返回按钮 -->
    <button
      @click="handleBackToRoleSelect"
      class="absolute top-8 left-8 bg-white/20 backdrop-blur-sm text-white p-3 rounded-full hover:bg-white/30 transition-all duration-300"
    >
      <ArrowLeft class="w-5 h-5" />
    </button>

    <div class="w-full max-w-md">
      <!-- 登录卡片 -->
      <div class="bg-white/95 backdrop-blur-sm rounded-2xl shadow-2xl p-8 transform transition-all duration-300 hover:scale-[1.02]">
        <!-- 系统标题 -->
        <div class="text-center mb-8">
          <div class="inline-flex items-center justify-center w-16 h-16 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full mb-4">
            <component :is="roleOptions.find(r => r.value === userRole)?.icon || User" class="w-8 h-8 text-white" />
          </div>
          <h1 class="text-3xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
            {{ getRoleTitle(userRole) }}登录
          </h1>
          <p class="text-gray-500 mt-2">请输入您的账号和密码</p>
        </div>

        <!-- 登录表单 -->
        <el-form
          @submit.prevent="handleLogin"
          :model="{ username, password }"
          label-position="top"
          class="space-y-6"
        >
          <!-- 账号输入 -->
          <el-form-item label="账号">
            <el-input
              v-model="username"
              placeholder="请输入账号"
              size="large"
              :prefix-icon="User"
              clearable
              @keyup.enter="handleLogin"
            />
          </el-form-item>

          <!-- 密码输入 -->
          <el-form-item label="密码">
            <el-input
              v-model="password"
              type="password"
              placeholder="请输入密码"
              size="large"
              :prefix-icon="Lock"
              show-password
              clearable
              @keyup.enter="handleLogin"
            />
          </el-form-item>

          <!-- 错误提示 -->
          <el-alert
            v-if="errorMessage"
            :title="errorMessage"
            type="error"
            :closable="false"
            show-icon
            class="mb-4"
          />

          <!-- 登录按钮 -->
          <el-button
            type="primary"
            size="large"
            :loading="loading"
            @click="handleLogin"
            class="w-full h-12 text-base font-semibold bg-gradient-to-r from-blue-500 to-purple-600 border-0 hover:from-blue-600 hover:to-purple-700 transition-all duration-300"
          >
            <span v-if="!loading">立即登录</span>
            <span v-else>登录中...</span>
          </el-button>
        </el-form>

        <!-- 快速登录和测试账号 -->
        <div class="mt-8 space-y-4">
          <!-- 快速登录按钮 -->
          <div class="text-center">
            <el-button
              type="success"
              size="large"
              class="w-full"
              @click="handleQuickLogin(userRole)"
            >
              ⚡ 快速登录{{ getRoleTitle(userRole) }}
            </el-button>
          </div>

          <!-- 测试账号信息 -->
          <div class="p-4 bg-gray-50 rounded-lg">
            <el-collapse>
              <el-collapse-item title="📋 测试账号信息" name="account">
                <div class="space-y-2 text-sm">
                  <div class="flex items-center justify-between p-2 bg-white rounded border">
                    <span class="flex items-center">
                      <User class="w-4 h-4 mr-2 text-blue-500" />
                      学生
                    </span>
                    <code class="text-xs bg-gray-100 px-2 py-1 rounded">student / student123</code>
                  </div>
                  <div class="flex items-center justify-between p-2 bg-white rounded border">
                    <span class="flex items-center">
                      <Avatar class="w-4 h-4 mr-2 text-green-500" />
                      教师
                    </span>
                    <code class="text-xs bg-gray-100 px-2 py-1 rounded">teacher / teacher123</code>
                  </div>
                  <div class="flex items-center justify-between p-2 bg-white rounded border">
                    <span class="flex items-center">
                      <UserFilled class="w-4 h-4 mr-2 text-red-500" />
                      管理员
                    </span>
                    <code class="text-xs bg-gray-100 px-2 py-1 rounded">admin / admin123</code>
                  </div>
                </div>
              </el-collapse-item>
            </el-collapse>
          </div>
        </div>
      </div>

      <!-- 底部装饰 -->
      <div class="text-center mt-6 text-white/80 text-sm">
        <p>© 2024 学生信息管理系统 - 基于 Vue 3 + Element Plus product by 郝晓东</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* 自定义动画 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.login-card {
  animation: fadeInUp 0.6s ease-out;
}

/* Element Plus 样式覆盖 */
:deep(.el-form-item__label) {
  font-weight: 600;
  color: #374151;
}

:deep(.el-input__wrapper) {
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

:deep(.el-input__wrapper:hover) {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

:deep(.el-select .el-input .el-select__caret) {
  color: #9ca3af;
}

:deep(.el-button) {
  border-radius: 8px;
  font-weight: 600;
  letter-spacing: 0.5px;
}

:deep(.el-collapse-item__header) {
  font-weight: 600;
  color: #6b7280;
}

:deep(.el-alert) {
  border-radius: 8px;
}
</style>
