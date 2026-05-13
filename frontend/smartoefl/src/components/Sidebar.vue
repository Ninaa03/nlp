<template>

<div class="w-64 bg-slate-900 min-h-screen p-6">

  <h1 class="text-3xl font-bold mb-10">
    SMARTTOEFL
  </h1>

  <nav class="space-y-4">

    <router-link
      to="/"
      class="block bg-slate-800 p-4 rounded-lg"
    >
      Dashboard
    </router-link>

    <router-link
      to="/practice"
      class="block bg-slate-800 p-4 rounded-lg"
    >
      Practice
    </router-link>

    <router-link
      to="/history"
      class="block bg-slate-800 p-4 rounded-lg"
    >
      History
    </router-link>

  </nav>

</div>

</template>