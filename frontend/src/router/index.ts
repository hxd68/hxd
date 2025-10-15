import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'role-select',
      component: () => import('../views/RoleSelectView.vue')
    },
    {
      path: '/login/:role',
      name: 'login',
      component: () => import('../views/LoginView.vue'),
      props: route => ({ role: route.params.role })
    },
    {
      path: '/admin/dashboard',
      name: 'admin-dashboard',
      component: () => import('../views/admin/AdminDashboard.vue'),
      meta: { requiresAuth: true, role: 'admin' }
    },
    {
      path: '/teacher/dashboard',
      name: 'teacher-dashboard',
      component: () => import('../views/teacher/TeacherDashboard.vue'),
      meta: { requiresAuth: true, role: 'teacher' }
    },
    {
      path: '/student/dashboard',
      name: 'student-dashboard',
      component: () => import('../views/student/StudentDashboard.vue'),
      meta: { requiresAuth: true, role: 'student' }
    },
    {
      path: '/role-select',
      name: 'role-select-page',
      component: () => import('../views/RoleSelectView.vue')
    },
   //  {
   //   path: '/student/grades',
   //   name: 'grade-query',
   //   component: () => import('../views/student/GradeQuery.vue'),
   //   meta: { requiresAuth: true, role: 'student' }
   // },
       {
     path: '/student/dashboard',
     name: 'student-dashboard',
     component: () => import('../views/student/StudentDashboard.vue'),
     meta: { requiresAuth: true, role: 'student' },
     children: [
       {
         path: 'grades',
         name: 'grade-query',
         component: () => import('../views/student/GradeQuery.vue')
       }
     ]
   }


  ],
})

// 路由守卫
router.beforeEach((to, from, next) => {
  // 如果路由需要认证
  if (to.meta.requiresAuth) {
    // 这里可以添加认证逻辑
    // 暂时允许访问
    next()
  } else {
    next()
  }
})

export default router
