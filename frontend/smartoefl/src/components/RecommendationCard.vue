<template>

<div class="bg-slate-900 p-6 rounded-xl">

  <h2 class="text-xl font-bold mb-4">
    AI Recommendation
  </h2>

  <div v-if="recommendation">

    <p class="mb-3">

      Main Weakness:

      <span class="text-red-400">

        {{ recommendation.main_weakness }}

      </span>

    </p>

    <p>

      {{ recommendation.recommendation }}

    </p>

  </div>

  <div v-else>

    Loading recommendation...

  </div>

</div>

</template>

<script setup>

defineProps({

  recommendation: Object

})

</script>   