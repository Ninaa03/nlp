<template>

<div class="bg-slate-900 p-6 rounded-xl">

  <h2 class="text-xl font-bold mb-4">
    Analytics
  </h2>

  <div class="space-y-3">

    <div>
      Total Questions:
      {{ analytics.total_questions }}
    </div>

    <div>
      Correct Answers:
      {{ analytics.correct_answers }}
    </div>

    <div>
      Wrong Answers:
      {{ analytics.wrong_answers }}
    </div>

    <div>
      Accuracy:
      {{ analytics.accuracy }}%
    </div>

    <div>
      Suggested Difficulty:
      {{ analytics.suggested_difficulty }}
    </div>

  </div>

</div>

</template>

<script setup>

defineProps({

  analytics: Object

})

</script>