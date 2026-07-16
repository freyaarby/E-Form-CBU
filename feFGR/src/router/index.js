import { createRouter, createWebHistory } from "vue-router";
import Dashboard from "@/views/DashboardViews/Dashboard.vue";
import FormGoodReturn from "@/views/DriverViews/FormGoodReturn.vue";
import PreviewGoodReturn from "@/views/GoodReturnViews/PreviewGoodReturn.vue";

const routes = [
  {
    path: "/",
    redirect: "/dashboard",
  },
  {
    path: "/dashboard",
    name: "Dashboard",
    component: Dashboard,
  },
  {
    path: "/good-return",
    name: "GoodReturn",
    component: FormGoodReturn,
  },
  {
    path: "/preview-good-return",
    name: "PreviewGoodReturn",
    component: PreviewGoodReturn
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;