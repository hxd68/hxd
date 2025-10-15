<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import {
  User,
  Document,
  DataAnalysis,
  Bell,
  Calendar,
  ChatDotRound,
  Notebook,
  Trophy,
  Clock
} from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()

// 模拟学生信息
const studentInfo = ref({
  name: '张三',
  studentId: '2021001',
  class: '计算机1班',
  grade: '大三',
  email: 'zhangsan@example.com',
  phone: '13800138001',
  avatar: ''
})

// 模拟成绩数据
const grades = ref([
  { course: '数据结构', score: 85, credit: 4, semester: '2023-2024第一学期', type: '必修', teacher: '王老师' },
  { course: '算法设计', score: 92, credit: 3, semester: '2023-2024第一学期', type: '必修', teacher: '李老师' },
  { course: '数据库原理', score: 78, credit: 3, semester: '2023-2024第一学期', type: '必修', teacher: '张老师' },
  { course: '软件工程', score: 88, credit: 4, semester: '2023-2024第二学期', type: '必修', teacher: '刘老师' },
  { course: '计算机网络', score: 95, credit: 3, semester: '2023-2024第二学期', type: '选修', teacher: '陈老师' }
])

// 模拟课程表数据
const schedule = ref([
  { time: '08:00-09:40', monday: '数据结构', tuesday: '', wednesday: '数据结构', thursday: '', friday: '算法设计' },
  { time: '10:00-11:40', monday: '', tuesday: '数据库原理', wednesday: '', thursday: '数据库原理', friday: '' },
  { time: '14:00-15:40', monday: '算法设计', tuesday: '', wednesday: '算法设计', thursday: '', friday: '计算机网络' },
  { time: '16:00-17:40', monday: '', tuesday: '计算机网络', wednesday: '', thursday: '计算机网络', friday: '' }
])

// 模拟通知数据
const notifications = ref([
  { id: 1, title: '数据结构期中考试通知', content: '数据结构期中考试将于下周三14:00在教3-201举行', date: '2024-01-15', type: 'exam', important: true },
  { id: 2, title: '算法设计作业截止提醒', content: '算法设计第三章作业请于本周五前提交', date: '2024-01-14', type: 'homework' },
  { id: 3, title: '选课通知', content: '下学期选课系统已开放，请及时选课', date: '2024-01-10', type: 'course' },
  { id: 4, title: '奖学金申请', content: '2024年奖学金申请开始，符合条件的同学请申请', date: '2024-01-08', type: 'scholarship' }
])

// 模拟作业数据
const homework = ref([
  { course: '数据结构', title: '第三章习题', deadline: '2024-01-20', status: 'pending', description: '完成教材第三章1-10题' },
  { course: '算法设计', title: '课程设计', deadline: '2024-01-25', status: 'pending', description: '实现贪心算法解决背包问题' },
  { course: '数据库原理', title: 'SQL练习', deadline: '2024-01-18', status: 'submitted', description: '完成SQL查询练习题' },
  { course: '计算机网络', title: '实验报告', deadline: '2024-01-22', status: 'graded', description: 'TCP协议分析实验报告', score: 90 }
])

const activeTab = ref('overview')

// 计算属性
const averageScore = computed(() => {
  const total = grades.value.reduce((sum, grade) => sum + grade.score, 0)
  return (total / grades.value.length).toFixed(1)
})

const totalCredits = computed(() => {
  return grades.value.reduce((sum, grade) => sum + grade.credit, 0)
})

const gpa = computed(() => {
  // 简化的GPA计算
  const scoreToGPA = (score: number) => {
    if (score >= 90) return 4.0
    if (score >= 85) return 3.7
    if (score >= 82) return 3.3
    if (score >= 78) return 3.0
    if (score >= 75) return 2.7
    if (score >= 72) return 2.3
    if (score >= 68) return 2.0
    if (score >= 64) return 1.5
    if (score >= 60) return 1.0
    return 0
  }

  const totalPoints = grades.value.reduce((sum, grade) => sum + scoreToGPA(grade.score) * grade.credit, 0)
  return (totalPoints / totalCredits.value).toFixed(2)
})

const urgentHomework = computed(() => {
  return homework.value.filter(hw => hw.status === 'pending').slice(0, 3)
})

const recentNotifications = computed(() => {
  return notifications.value.slice(0, 3)
})

// 操作方法
const handleViewGradeDetail = () => {
  ElMessage.info('成绩详情功能开发中...')
}

const handleCourseSelection = () => {
  ElMessage.info('选课功能开发中...')
}

const handleViewSchedule = () => {
  activeTab.value = 'schedule'
}

const handleViewNotification = (notification: any) => {
  ElMessage.info(`查看通知: ${notification.title}`)
}

const handleHomeworkDetail = (hw: any) => {
  ElMessage.info(`查看作业: ${hw.title}`)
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
            <div class="w-8 h-8 bg-gradient-to-r from-blue-500 to-cyan-600 rounded-lg flex items-center justify-center">
              <User class="w-5 h-5 text-white" />
            </div>
            <h1 class="ml-3 text-xl font-bold text-gray-900">学生门户</h1>
          </div>

          <div class="flex items-center space-x-4">
            <el-button :icon="Notebook" @click="handleCourseSelection">选课系统</el-button>
            <el-button :icon="Calendar" @click="handleViewSchedule">课程表</el-button>
            <el-dropdown>
              <el-avatar :size="40" :src="studentInfo.avatar" :icon="User" />
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item>个人信息</el-dropdown-item>
                  <el-dropdown-item>修改密码</el-dropdown-item>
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
        <!-- 学生信息卡片 -->
        <div class="p-4 border-b border-gray-200">
          <div class="text-center">
            <el-avatar :size="60" :src="studentInfo.avatar" :icon="User" class="mb-3" />
            <h3 class="font-semibold text-gray-900">{{ studentInfo.name }}</h3>
            <p class="text-sm text-gray-600">{{ studentInfo.studentId }}</p>
            <p class="text-xs text-gray-500 mt-1">{{ studentInfo.class }} | {{ studentInfo.grade }}</p>
          </div>
        </div>

        <nav class="p-4">
          <div class="space-y-2">
            <button class="w-full text-left px-4 py-3 rounded-lg bg-blue-50 text-blue-700 font-medium">
              <User class="inline-block w-5 h-5 mr-3" />
              个人信息
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Document class="inline-block w-5 h-5 mr-3" />
              成绩查询
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <BookOpen class="inline-block w-5 h-5 mr-3" />
              选课系统
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Calendar class="inline-block w-5 h-5 mr-3" />
              课程表
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <ChatDotRound class="inline-block w-5 h-5 mr-3" />
              作业管理
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Bell class="inline-block w-5 h-5 mr-3" />
              通知公告
            </button>
          </div>
        </nav>
      </aside>

      <!-- 主要内容区 -->
      <main class="flex-1 p-6">
        <!-- 概览页面 -->
        <div v-if="activeTab === 'overview'">
          <!-- 欢迎信息 -->
          <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-900">欢迎回来，{{ studentInfo.name }}同学！</h2>
            <p class="text-gray-600 mt-1">今天是个学习的好日子，加油！</p>
          </div>

          <!-- 统计卡片 -->
          <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
            <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
              <div class="flex items-center">
                <div class="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                  <DataAnalysis class="w-6 h-6 text-blue-600" />
                </div>
                <div class="ml-4">
                  <p class="text-sm text-gray-600">平均成绩</p>
                  <p class="text-2xl font-bold text-gray-900">{{ averageScore }}</p>
                </div>
              </div>
            </div>

            <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
              <div class="flex items-center">
                <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                  <Trophy class="w-6 h-6 text-green-600" />
                </div>
                <div class="ml-4">
                  <p class="text-sm text-gray-600">GPA</p>
                  <p class="text-2xl font-bold text-gray-900">{{ gpa }}</p>
                </div>
              </div>
            </div>

            <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
              <div class="flex items-center">
                <div class="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
                  <BookOpen class="w-6 h-6 text-purple-600" />
                </div>
                <div class="ml-4">
                  <p class="text-sm text-gray-600">总学分</p>
                  <p class="text-2xl font-bold text-gray-900">{{ totalCredits }}</p>
                </div>
              </div>
            </div>

            <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
              <div class="flex items-center">
                <div class="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center">
                  <Clock class="w-6 h-6 text-orange-600" />
                </div>
                <div class="ml-4">
                  <p class="text-sm text-gray-600">待交作业</p>
                  <p class="text-2xl font-bold text-gray-900">{{ homework.filter(hw => hw.status === 'pending').length }}</p>
                </div>
              </div>
            </div>
          </div>

          <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <!-- 最近的作业 -->
            <div class="bg-white rounded-xl shadow-sm p-6">
              <div class="flex items-center justify-between mb-4">
                <h3 class="text-lg font-semibold text-gray-900">待交作业</h3>
                <el-button text size="small" @click="activeTab = 'homework'">查看全部</el-button>
              </div>
              <div class="space-y-3">
                <div
                  v-for="hw in urgentHomework"
                  :key="hw.title"
                  class="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow cursor-pointer"
                  @click="handleHomeworkDetail(hw)"
                >
                  <div class="flex items-start justify-between">
                    <div>
                      <h4 class="font-medium text-gray-900">{{ hw.title }}</h4>
                      <p class="text-sm text-gray-600 mt-1">{{ hw.course }}</p>
                      <p class="text-xs text-gray-500 mt-2">{{ hw.description }}</p>
                    </div>
                    <div class="text-right">
                      <el-tag type="warning" size="small">{{ hw.deadline }}</el-tag>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <!-- 最近的通知 -->
            <div class="bg-white rounded-xl shadow-sm p-6">
              <div class="flex items-center justify-between mb-4">
                <h3 class="text-lg font-semibold text-gray-900">通知公告</h3>
                <el-button text size="small" @click="activeTab = 'notifications'">查看全部</el-button>
              </div>
              <div class="space-y-3">
                <div
                  v-for="notification in recentNotifications"
                  :key="notification.id"
                  class="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow cursor-pointer"
                  @click="handleViewNotification(notification)"
                >
                  <div class="flex items-start justify-between">
                    <div>
                      <div class="flex items-center">
                        <h4 class="font-medium text-gray-900">{{ notification.title }}</h4>
                        <el-tag v-if="notification.important" type="danger" size="small" class="ml-2">重要</el-tag>
                      </div>
                      <p class="text-sm text-gray-600 mt-1">{{ notification.content }}</p>
                    </div>
                  </div>
                  <p class="text-xs text-gray-500 mt-2">{{ notification.date }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 成绩查询页面 -->
        <div v-if="activeTab === 'grades'" class="bg-white rounded-xl shadow-sm p-6">
          <div class="flex items-center justify-between mb-6">
            <h3 class="text-lg font-semibold text-gray-900">成绩查询</h3>
            <el-button type="primary" @click="handleViewGradeDetail">成绩分析</el-button>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
            <div class="bg-blue-50 rounded-lg p-4">
              <p class="text-sm text-blue-600 mb-1">平均成绩</p>
              <p class="text-2xl font-bold text-blue-700">{{ averageScore }}</p>
            </div>
            <div class="bg-green-50 rounded-lg p-4">
              <p class="text-sm text-green-600 mb-1">GPA</p>
              <p class="text-2xl font-bold text-green-700">{{ gpa }}</p>
            </div>
            <div class="bg-purple-50 rounded-lg p-4">
              <p class="text-sm text-purple-600 mb-1">总学分</p>
              <p class="text-2xl font-bold text-purple-700">{{ totalCredits }}</p>
            </div>
          </div>

          <el-table :data="grades" stripe>
            <el-table-column prop="semester" label="学期" width="150" />
            <el-table-column prop="course" label="课程名称" width="150" />
            <el-table-column prop="type" label="课程类型" width="100">
              <template #default="{ row }">
                <el-tag :type="row.type === '必修' ? 'primary' : 'success'" size="small">
                  {{ row.type }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="credit" label="学分" width="80" />
            <el-table-column prop="score" label="成绩" width="100">
              <template #default="{ row }">
                <el-tag :type="row.score >= 90 ? 'success' : row.score >= 80 ? 'warning' : 'danger'" size="small">
                  {{ row.score }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="teacher" label="任课教师" />
          </el-table>
        </div>

        <!-- 课程表页面 -->
        <div v-if="activeTab === 'schedule'" class="bg-white rounded-xl shadow-sm p-6">
          <h3 class="text-lg font-semibold text-gray-900 mb-6">课程表</h3>
          <div class="overflow-x-auto">
            <table class="w-full border-collapse">
              <thead>
                <tr class="bg-gray-50">
                  <th class="border border-gray-200 px-4 py-2 text-left">时间</th>
                  <th class="border border-gray-200 px-4 py-2 text-center">周一</th>
                  <th class="border border-gray-200 px-4 py-2 text-center">周二</th>
                  <th class="border border-gray-200 px-4 py-2 text-center">周三</th>
                  <th class="border border-gray-200 px-4 py-2 text-center">周四</th>
                  <th class="border border-gray-200 px-4 py-2 text-center">周五</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(row, index) in schedule" :key="index">
                  <td class="border border-gray-200 px-4 py-2 bg-gray-50 font-medium">{{ row.time }}</td>
                  <td v-for="day in ['monday', 'tuesday', 'wednesday', 'thursday', 'friday']" :key="day" class="border border-gray-200 px-4 py-2 text-center">
                    <div v-if="row[day]" class="bg-blue-100 text-blue-800 px-2 py-1 rounded text-sm">
                      {{ row[day] }}
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- 作业管理页面 -->
        <div v-if="activeTab === 'homework'" class="bg-white rounded-xl shadow-sm p-6">
          <h3 class="text-lg font-semibold text-gray-900 mb-6">作业管理</h3>
          <el-table :data="homework" stripe>
            <el-table-column prop="course" label="课程" width="120" />
            <el-table-column prop="title" label="作业标题" />
            <el-table-column prop="deadline" label="截止日期" width="120" />
            <el-table-column prop="status" label="状态" width="100">
              <template #default="{ row }">
                <el-tag :type="row.status === 'graded' ? 'success' : row.status === 'submitted' ? 'warning' : 'danger'" size="small">
                  {{ row.status === 'graded' ? '已批改' : row.status === 'submitted' ? '已提交' : '待提交' }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="score" label="分数" width="80">
              <template #default="{ row }">
                <span v-if="row.score">{{ row.score }}</span>
                <span v-else class="text-gray-400">-</span>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="100">
              <template #default="{ row }">
                <el-button size="small" @click="handleHomeworkDetail(row)">查看</el-button>
              </template>
            </el-table-column>
          </el-table>
        </div>

        <!-- 通知公告页面 -->
        <div v-if="activeTab === 'notifications'" class="bg-white rounded-xl shadow-sm p-6">
          <h3 class="text-lg font-semibold text-gray-900 mb-6">通知公告</h3>
          <div class="space-y-4">
            <div
              v-for="notification in notifications"
              :key="notification.id"
              class="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow"
            >
              <div class="flex items-start justify-between">
                <div>
                  <div class="flex items-center">
                    <h4 class="font-semibold text-gray-900">{{ notification.title }}</h4>
                    <el-tag v-if="notification.important" type="danger" size="small" class="ml-2">重要</el-tag>
                    <el-tag :type="notification.type === 'exam' ? 'danger' : notification.type === 'homework' ? 'warning' : 'info'" size="small" class="ml-2">
                      {{ notification.type === 'exam' ? '考试' : notification.type === 'homework' ? '作业' : notification.type === 'course' ? '课程' : '奖学金' }}
                    </el-tag>
                  </div>
                  <p class="text-gray-600 mt-2">{{ notification.content }}</p>
                  <p class="text-sm text-gray-500 mt-3">{{ notification.date }}</p>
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
