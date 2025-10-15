<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import {
  UserFilled,
  Avatar,
  DataAnalysis,
  Setting,
  Bell,
  Search,
  Plus,
  Edit,
  Delete,
  View,
  Download,
  Upload,
  Refresh
} from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()

// 模拟数据
const students = ref([
  { id: 1, name: '张三', studentId: '2021001', class: '计算机1班', grade: '大三', email: 'zhangsan@example.com', phone: '13800138001', status: 'active' },
  { id: 2, name: '李四', studentId: '2021002', class: '计算机1班', grade: '大三', email: 'lisi@example.com', phone: '13800138002', status: 'active' },
  { id: 3, name: '王五', studentId: '2021003', class: '计算机2班', grade: '大二', email: 'wangwu@example.com', phone: '13800138003', status: 'inactive' },
  { id: 4, name: '赵六', studentId: '2021004', class: '计算机2班', grade: '大二', email: 'zhaoliu@example.com', phone: '13800138004', status: 'active' },
])

const teachers = ref([
  { id: 1, name: '王老师', teacherId: 'T001', department: '计算机系', email: 'wang@example.com', phone: '13900139001', courses: ['数据结构', '算法设计'] },
  { id: 2, name: '李老师', teacherId: 'T002', department: '计算机系', email: 'li@example.com', phone: '13900139002', courses: ['数据库', '软件工程'] },
])

const searchQuery = ref('')
const activeTab = ref('students')

// 计算属性
const filteredStudents = computed(() => {
  return students.value.filter(student =>
    student.name.includes(searchQuery.value) ||
    student.studentId.includes(searchQuery.value) ||
    student.class.includes(searchQuery.value)
  )
})

const filteredTeachers = computed(() => {
  return teachers.value.filter(teacher =>
    teacher.name.includes(searchQuery.value) ||
    teacher.teacherId.includes(searchQuery.value)
  )
})

// 统计数据
const statistics = computed(() => ({
  totalStudents: students.value.length,
  activeStudents: students.value.filter(s => s.status === 'active').length,
  totalTeachers: teachers.value.length,
  totalClasses: [...new Set(students.value.map(s => s.class))].length
}))

// 操作方法
const handleAddStudent = () => {
  ElMessage.info('添加学生功能开发中...')
}

const handleEditStudent = (student: any) => {
  ElMessage.info(`编辑学生: ${student.name}`)
}

const handleDeleteStudent = async (student: any) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除学生 ${student.name} 吗？`,
      '确认删除',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning',
      }
    )
    ElMessage.success('删除成功')
  } catch {
    ElMessage.info('已取消删除')
  }
}

const handleViewStudent = (student: any) => {
  ElMessage.info(`查看学生详情: ${student.name}`)
}

const handleExportData = () => {
  ElMessage.success('数据导出中...')
}

const handleRefresh = () => {
  ElMessage.success('数据已刷新')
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
            <div class="w-8 h-8 bg-gradient-to-r from-purple-500 to-pink-600 rounded-lg flex items-center justify-center">
              <UserFilled class="w-5 h-5 text-white" />
            </div>
            <h1 class="ml-3 text-xl font-bold text-gray-900">管理员控制台</h1>
          </div>

          <div class="flex items-center space-x-4">
            <el-button type="primary" :icon="Download" @click="handleExportData">导出数据</el-button>
            <el-button :icon="Refresh" @click="handleRefresh">刷新</el-button>
            <el-dropdown>
              <el-avatar :size="40" :icon="UserFilled" />
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item>个人信息</el-dropdown-item>
                  <el-dropdown-item>系统设置</el-dropdown-item>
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
        <nav class="p-4">
          <div class="space-y-2">
            <button class="w-full text-left px-4 py-3 rounded-lg bg-purple-50 text-purple-700 font-medium">
              <UserFilled class="inline-block w-5 h-5 mr-3" />
              用户管理
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <DataAnalysis class="inline-block w-5 h-5 mr-3" />
              数据统计
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Setting class="inline-block w-5 h-5 mr-3" />
              系统设置
            </button>
            <button class="w-full text-left px-4 py-3 rounded-lg hover:bg-gray-50 text-gray-700">
              <Bell class="inline-block w-5 h-5 mr-3" />
              通知管理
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
                <UserFilled class="w-6 h-6 text-blue-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">学生总数</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.totalStudents }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                <Avatar class="w-6 h-6 text-green-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">教师总数</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.totalTeachers }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
                <DataAnalysis class="w-6 h-6 text-purple-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">班级总数</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.totalClasses }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div class="flex items-center">
              <div class="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center">
                <Setting class="w-6 h-6 text-orange-600" />
              </div>
              <div class="ml-4">
                <p class="text-sm text-gray-600">活跃学生</p>
                <p class="text-2xl font-bold text-gray-900">{{ statistics.activeStudents }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- 用户管理区域 -->
        <div class="bg-white rounded-xl shadow-sm">
          <!-- 标签页 -->
          <div class="border-b border-gray-200">
            <div class="flex items-center justify-between p-4">
              <div class="flex space-x-8">
                <button
                  @click="activeTab = 'students'"
                  :class="activeTab === 'students' ? 'text-purple-600 border-purple-600' : 'text-gray-600 border-transparent'"
                  class="pb-3 px-1 border-b-2 font-medium"
                >
                  学生管理
                </button>
                <button
                  @click="activeTab = 'teachers'"
                  :class="activeTab === 'teachers' ? 'text-purple-600 border-purple-600' : 'text-gray-600 border-transparent'"
                  class="pb-3 px-1 border-b-2 font-medium"
                >
                  教师管理
                </button>
              </div>

              <div class="flex items-center space-x-3">
                <el-input
                  v-model="searchQuery"
                  placeholder="搜索..."
                  :prefix-icon="Search"
                  class="w-64"
                />
                <el-button type="primary" :icon="Plus" @click="handleAddStudent">
                  添加用户
                </el-button>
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
              <el-table-column prop="status" label="状态" width="100">
                <template #default="{ row }">
                  <el-tag :type="row.status === 'active' ? 'success' : 'danger'">
                    {{ row.status === 'active' ? '正常' : '停用' }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column label="操作" width="200">
                <template #default="{ row }">
                  <el-button-group>
                    <el-button size="small" :icon="View" @click="handleViewStudent(row)" />
                    <el-button size="small" :icon="Edit" @click="handleEditStudent(row)" />
                    <el-button size="small" type="danger" :icon="Delete" @click="handleDeleteStudent(row)" />
                  </el-button-group>
                </template>
              </el-table-column>
            </el-table>
          </div>

          <!-- 教师列表 -->
          <div v-if="activeTab === 'teachers'" class="p-6">
            <el-table :data="filteredTeachers" stripe>
              <el-table-column prop="teacherId" label="工号" width="100" />
              <el-table-column prop="name" label="姓名" width="120" />
              <el-table-column prop="department" label="部门" width="150" />
              <el-table-column prop="email" label="邮箱" />
              <el-table-column prop="phone" label="电话" width="120" />
              <el-table-column prop="courses" label="授课" width="200">
                <template #default="{ row }">
                  <el-tag v-for="course in row.courses" :key="course" size="small" class="mr-1">
                    {{ course }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column label="操作" width="150">
                <template #default="{ row }">
                  <el-button-group>
                    <el-button size="small" :icon="Edit" />
                    <el-button size="small" type="danger" :icon="Delete" />
                  </el-button-group>
                </template>
              </el-table-column>
            </el-table>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<style scoped>
/* 自定义样式 */
</style>