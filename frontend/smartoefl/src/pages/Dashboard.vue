<template>

<div class="flex bg-slate-950 text-white min-h-screen">

  <Sidebar />

  <div class="flex-1 p-10">

    <h1 class="text-5xl font-bold mb-10">
      Dashboard
    </h1>

    <LoadingSpinner v-if="loading" />

    <div
      v-else
      class="grid grid-cols-2 gap-6"
    >

      <DashboardCard
        :analytics="analytics"
      />

      <RecommendationCard
        :recommendation="recommendation"
      />

    </div>

  </div>

</div>

</template>

<script setup>

import { ref, onMounted } from "vue";

import api from "../services/api";

import Sidebar from "../components/Sidebar.vue";

import DashboardCard from "../components/DashboardCard.vue";

import RecommendationCard from "../components/RecommendationCard.vue";

import LoadingSpinner from "../components/LoadingSpinner.vue";

const analytics = ref({});

const recommendation = ref(null);

const loading = ref(true);

const loadDashboard = async () => {

  try {

    const analyticsResponse =
      await api.get("/analytics");

    analytics.value =
      analyticsResponse.data;

    const recommendationResponse =
      await api.get("/recommendation");

    recommendation.value =
      recommendationResponse.data;

  }

  catch (error) {

    console.log(error);

  }

  finally {

    loading.value = false;

  }
};

onMounted(() => {

  loadDashboard();

});

</script>