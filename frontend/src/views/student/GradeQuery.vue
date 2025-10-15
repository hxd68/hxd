#file:C:\Users\lenovo\Desktop\PuStu\frontend\src\views\student\GradeQuery.vue
GradeQuery.vue
<script setup lang="ts">
import { ref, computed } from 'vue'
import { Document, DataAnalysis, Trophy } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

// 模拟成绩数据
const grades = ref([
  { course: '数据结构', score: 85, credit: 4, semester: '2023-2024第一学期', type: '必修', teacher: '王老师' },
  { course: '算法设计', score: 92, credit: 3, semester: '2023-2024第一学期', type: '必修', teacher: '李老师' },
  { course: '数据库原理', score: 78, credit: 3, semester: '2023-2024第一学期', type: '必修', teacher: '张老师' },
  { course: '软件工程', score: 88, credit: 4, semester: '2023-2024第二学期', type: '必修', teacher: '刘老师' },
  { course: '计算机网络', score: 95, credit: 3, semester: '2023-2024第二学期', type: '选修', teacher: '陈老师' }
])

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

// 操作方法
const handleViewGradeDetail = () => {
  ElMessage.info('成绩详情功能开发中...')
}
</script>

<template>
  <div class="bg-white rounded-xl shadow-sm p-6">
    <div class="flex items-center justify-between mb-6">
      <h3 class="text-lg font-semibold text-gray-900">成绩查询</h3>
      <el-button type="primary" @click="handleViewGradeDetail">成绩分析</el-button>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
      <div class="bg-blue-50 rounded-lg p-4">
        <div class="flex items-center">
          <div class="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
            <DataAnalysis class="w-5 h-5 text-blue-600" />
          </div>
          <div class="ml-3">
            <p class="text-sm text-blue-600 mb-1">平均成绩</p>
            <p class="text-xl font-bold text-blue-700">{{ averageScore }}</p>
          </div>
        </div>
      </div>

      <div class="bg-green-50 rounded-lg p-4">
        <div class="flex items-center">
          <div class="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
            <Trophy class="w-5 h-5 text-green-600" />
          </div>
          <div class="ml-3">
            <p class="text-sm text-green-600 mb-1">GPA</p>
            <p class="text-xl font-bold text-green-700">{{ gpa }}</p>
          </div>
        </div>
      </div>

      <div class="bg-purple-50 rounded-lg p-4">
        <div class="flex items-center">
          <div class="w-10 h-10 bg-purple-100 rounded-lg flex items-center justify-center">
            <Document class="w-5 h-5 text-purple-600" />
          </div>
          <div class="ml-3">
            <p class="text-sm text-purple-600 mb-1">总学分</p>
            <p class="text-xl font-bold text-purple-700">{{ totalCredits }}</p>
          </div>
        </div>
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
</template>

<style scoped>
/* 自定义样式 */
</style>
