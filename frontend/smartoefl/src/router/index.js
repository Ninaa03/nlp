import { createRouter, createWebHistory } from "vue-router";

import Dashboard from "../pages/Dashboard.vue";

import Practice from "../pages/Practice.vue";

import History from "../pages/History.vue";

const routes = [

  {
    path: "/",
    component: Dashboard
  },

  {
    path: "/practice",
    component: Practice
  },

  {
    path: "/history",
    component: History
  }
];

const router = createRouter({

  history: createWebHistory(),

  routes
});

export default router;