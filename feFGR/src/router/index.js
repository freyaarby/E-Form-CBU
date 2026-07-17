import { createRouter, createWebHistory } from "vue-router";
import Dashboard from "@/views/Dashboard.vue";
import PreviewGoodReturn from "../views/Forms/GoodReturnForm/PreviewGoodReturn.vue";
import InputFormGoodReturn from "../views/Forms/GoodReturnForm/InputFormGoodReturn.vue";
import InputBAP from "../views/Forms/BAPForm/InputBAP.vue";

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
    path: "/form-good-return",
    name: "FormGoodReturn",
    component: InputFormGoodReturn,
  },
  {
    path: "/preview-good-return",
    name: "PreviewGoodReturn",
    component: PreviewGoodReturn
  },
  {
    path: "/form-bap",
    name: "FormBAP",
    component: InputBAP
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;