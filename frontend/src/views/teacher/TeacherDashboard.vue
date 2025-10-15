<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import {
  Avatar,
  DataAnalysis,
  Document,
  Bell,
  Search,
  Plus,
  Edit,
  View,
  ChatDotRound,
  Calendar,
  List
} from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()

// 模拟教师信息
const teacherInfo = ref({
  name: '王老师',
  teacherId: 'T001',
  department: '计算机系',
  email: 'wang@example.com',
  classes: ['计算机1班', '计算机2班'],
  courses: ['数据结构', '算法设计']
})

// 模拟学生数据（仅显示教师所带班级的学生）
const students = ref([
  { id: 1, name: '张三', studentId: '2021001', class: '计算机1班', grade: '大三', email: 'zhangsan@example.com', phone: '13800138001' },
  { id: 2, name: '李四', studentId: '2021002', class: '计算机1班', grade: '大三', email: 'lisi@example.com', phone: '13800138002' },
  { id: 3, name: '王五', studentId: '2021003', class: '计算机1班', grade: '大三', email: 'wangwu@example.com', phone: '13800138003' },
  { id: 4, name: '赵六', studentId: '2021004', class: '计算机2班', grade: '大三', email: 'zhaoliu@example.com', phone: '13800138004' },
])

// 模拟成绩数据
const grades = ref([
  { studentName: '张三', course: '数据结构', score: 85, examDate: '2024-01-15', type: '期中考试' },
  { studentName: '张三', course: '算法设计', score: 92, examDate: '2024-01-20', type: '期末考试' },
  { studentName: '李四', course: '数据结构', score: 78, examDate: '2024-01-15', type: '期中考试' },
  { studentName: '李四', course: '算法设计', score: 88, examDate: '2024-01-20', type: '期末考试' },
])

// 模拟通知数据
const notifications = ref([
  { id: 1, title: '期中考试安排', content: '数据结构期中考试将于下周三举行', date: '2024-01-10', type: 'exam' },
  { id: 2, title: '作业提醒', content: '请同学们按时完成算法设计作业', date: '2024-01-08', type: 'homework' },
  { id: 3, title: '课程调整', content: '本周五的数据结构课程调整到下午', date: '2024-01-05', type: 'schedule' },
])

const searchQuery = ref('')
const activeTab = ref('students')
const selectedClass = ref('全部')

// 计算属性
const filteredStudents = computed(() => {
  let filtered = students.value
  if (selectedClass.value !== '全部') {
    filtered = filtered.filter(student => student.class === selectedClass.value)
  }
  if (searchQuery.value) {
    filtered = filtered.filter(student =>
      student.name.includes(searchQuery.value) ||
      student.studentId.includes(searchQuery.value)
    )
  }
  return filtered
})

const classOptions = computed(() => {
  return ['全部', ...teacherInfo.value.classes]
})

// 统计数据
const statistics = computed(() => ({
  totalStudents: students.value.length,
  totalClasses: teacherInfo.value.classes.length,
  totalCourses: teacherInfo.value.courses.length,
  recentGrades: grades.value.filter(g => {
    const examDate = new Date(g.examDate)
    const thirtyDaysAgo = new Date()
    thirtyDaysAgo.setDate(thirtyDaysAgo.getDate() - 30)
    return examDate > thirtyDaysAgo
  }).length
}))

// 操作方法
const handleAddGrade = () => {
  ElMessage.info('录入成绩功能开发中...')
}

const handleEditGrade = (grade: any) => {
  ElMessage.info(`编辑成绩: ${grade.studentName} - ${grade.course}`)
}

const handleViewStudent = (student: any) => {
  ElMessage.info(`查看学生详情: ${student.name}`)
}

const handleSendNotification = () => {
  ElMessage.info('发送通知功能开发中...')
}

const handleViewSchedule = () => {
  ElMessage.info('查看课程表功能开发中...')
}

const handleLogout = () => {
  router.push('/role-select')
}
</script>

<template>
  <div class="min-h-screen bg-gray-50">
    <!-- 顶部导航栏 -->
    <header class="bg-white shadow-sm border-b border-gray-200">
      <div class="px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          <div class="flex items-center">
            <div class="w-8 h-8 bg-gradient-to-r from-green-500 to-emerald-600 rounded-lg flex items-center justify-center">
              <Avatar class="w-5 h-5 text-white" />
            </div>
            <h1 class="ml-3 text-xl font-bold text-gray-900">教师工作台</h1>
          </div>

          <div class="flex items-center space-x-4">
            <el-button type="primary" :icon="ChatDotRound" @click="handleSendNotification">发布通知</el-button>
            <el-button :icon="Calendar" @click="handleViewSchedule">课程表</el-button>
            <el-dropdown>
              <el-avatar :size="40" :icon="Avatar" />
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item>个人信息</el-dropdown-item>
                  <el-dropdown-item>教学统计</el-dropdown-item>
                  <el-dropdown-item divided @click="handleLogout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </div>
      </div>
    </header>

    <div class="flex">
      <!-- 侧边栏 -->
      <aside class="w-64 bg-white shadow-lg min-h-screen">
        <!-- 教师信息卡片 -->
        <div class="p-4 border-b border-gray-200">
          <div class="text-center">
            <el-avatar :size="60" :icon="Avatar" class="mb-3" />
            <h3 class="font-semibold text-gray-900">{{ teacherInfo.name }}</h3>
            <p class="text-sm text-gray-600">{{ teacherInfo.teacherId }}</p>
            <p class="text-xs text-gray-500 mt-1">{{ teacherInfo.department }}</p>
          </div>
        </div>

        <nav class="p-4">
          <div class="space-y-2">
            <button class="w-full text-left px-4 py-3 rounded-lg bg-green-50 text-green-700 font-medium">
              <Avatar class="inline-block w-5 h-5 mr-3" />
              学生管理
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Document class="inline-block w-5 h-5 mr-3" />
              成绩管理
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <DataAnalysis class="inline-block w-5 h-5 mr-3" />
              教学统计
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Bell class="inline-block w-5 h-5 mr-3" />
              通知管理
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Calendar class="inline-block w-5 h-5 mr-3" />
              课程安排
            </button>
          </div>
        </nav>
      </aside>

      <!-- 主要内容区 -->
      <main class="flex-1 p-6">
        <!-- 统计卡片 -->
        <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                <Avatar class="w-6 h-6 text-blue-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">我的学生</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.totalStudents }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                <List class="w-6 h-6 text-green-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">授课班级</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.totalClasses }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
                <Document class="w-6 h-6 text-purple-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">授课课程</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.totalCourses }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center">
                <DataAnalysis class="w-6 h-6 text-orange-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">近期考试</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.recentGrades }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- 管理区域 -->
        <div class="bg-white rounded-xl shadow-sm">
          <!-- 标签页 -->
          <div class="border-b border-gray-200">
            <div class="flex items-center justify-between p-4">
              <div class="flex space-x-8">
                <button
                  @click="activeTab = 'students'"
                  :class="activeTab === 'students' ? 'text-green-600 border-green-600' : 'text-gray-600 border-transparent'"
                  class="pb-3 px-1 border-b-2 font-medium"
                >
                  学生管理
                </button>
                <button
                  @click="activeTab = 'grades'"
                  :class="activeTab === 'grades' ? 'text-green-600 border-green-600' : 'text-gray-600 border-transparent'"
                  class="pb-3 px-1 border-b-2 font-medium"
                >
                  成绩管理
                </button>
                <button
                  @click="activeTab = 'notifications'"
                  :class="activeTab === 'notifications' ? 'text-green-600 border-green-600' : 'text-gray-600 border-transparent'"
                  class="pb-3 px-1 border-b-2 font-medium"
                >
                  通知公告
                </button>
              </div>

              <div v-if="activeTab === 'students'" class="flex items-center space-x-3">
                <el-select v-model="selectedClass" class="w-32">
                  <el-option
                    v-for="cls in classOptions"
                    :key="cls"
                    :label="cls"
                    :value="cls"
                  />
                </el-select>
                <el-input
                  v-model="searchQuery"
                  placeholder="搜索学生..."
                  :prefix-icon="Search"
                  class="w-64"
                />
              </div>
            </div>
          </div>

          <!-- 学生列表 -->
          <div v-if="activeTab === 'students'" class="p-6">
            <el-table :data="filteredStudents" stripe>
              <el-table-column prop="studentId" label="学号" width="100" />
              <el-table-column prop="name" label="姓名" width="120" />
              <el-table-column prop="class" label="班级" width="120" />
              <el-table-column prop="grade" label="年级" width="100" />
              <el-table-column prop="email" label="邮箱" />
              <el-table-column prop="phone" label="电话" width="120" />
              <el-table-column label="操作" width="150">
                <template #default="{ row }">
                  <el-button-group>
                    <el-button size="small" :icon="View" @click="handleViewStudent(row)" />
                    <el-button size="small" :icon="Edit" />
                  </el-button-group>
                </template>
              </el-table-column>
            </el-table>
          </div>

          <!-- 成绩管理 -->
          <div v-if="activeTab === 'grades'" class="p-6">
            <div class="mb-4 flex justify-between items-center">
              <h3 class="text-lg font-semibold">成绩录入</h3>
              <el-button type="primary" :icon="Plus" @click="handleAddGrade">录入成绩</el-button>
            </div>
            <el-table :data="grades" stripe>
              <el-table-column prop="studentName" label="学生姓名" width="120" />
              <el-table-column prop="course" label="课程" width="120" />
              <el-table-column prop="score" label="成绩" width="100">
                <template #default="{ row }">
                  <el-tag :type="row.score >= 90 ? 'success' : row.score >= 80 ? 'warning' : 'danger'">
                    {{ row.score }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="type" label="考试类型" width="120" />
              <el-table-column prop="examDate" label="考试日期" width="120" />
              <el-table-column label="操作" width="100">
                <template #default="{ row }">
                  <el-button size="small" :icon="Edit" @click="handleEditGrade(row)" />
                </template>
              </el-table-column>
            </el-table>
          </div>

          <!-- 通知公告 -->
          <div v-if="activeTab === 'notifications'" class="p-6">
            <div class="mb-4 flex justify-between items-center">
              <h3 class="text-lg font-semibold">通知公告</h3>
              <el-button type="primary" :icon="Plus" @click="handleSendNotification">发布通知</el-button>
            </div>
            <div class="space-y-4">
              <div
                v-for="notification in notifications"
                :key="notification.id"
                class="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow"
              >
                <div class="flex items-start justify-between">
                  <div>
                    <h4 class="font-semibold text-gray-900">{{ notification.title }}</h4>
                    <p class="text-gray-600 mt-1">{{ notification.content }}</p>
                    <div class="flex items-center mt-2 text-sm text-gray-500">
                      <el-tag :type="notification.type === 'exam' ? 'danger' : notification.type === 'homework' ? 'warning' : 'info'" size="small">
                        {{ notification.type === 'exam' ? '考试' : notification.type === 'homework' ? '作业' : '课程' }}
                      </el-tag>
                      <span class="ml-2">{{ notification.date }}</span>
                    </div>
                  </div>
                  <el-button size="small" text>编辑</el-button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<style scoped>
/* 自定义样式 */
</style>