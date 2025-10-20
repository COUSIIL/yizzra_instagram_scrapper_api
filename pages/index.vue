<!-- nuxt-app/pages/index.vue -->
<template>
  <div class="container" :class="theme">
    <button @click="toggleTheme" class="theme-toggle">
      {{ theme === 'light' ? '🌙' : '☀️' }}
    </button>
    <header class="main-header">
      <h1>📱 Instagram Reels Scraper</h1>
      <p>Discover and analyze trending Instagram Reels content</p>
    </header>

    <div class="main-content">
      <aside class="sidebar">
        <h2>⚙️ Configuration</h2>
        <div class="form-group">
          <label for="keyword">🔍 Search Keyword</label>
          <input type="text" id="keyword" v-model="keyword" placeholder="e.g., fashion, tech" />
        </div>
        <div class="form-group">
          <label for="limit">Number of Reels</label>
          <input type="range" id="limit" v-model.number="limit" min="10" max="200" step="10" />
          <span>{{ limit }}</span>
        </div>
        <button @click="startScraping" :disabled="scraping || !keyword" class="scrape-button">
          {{ scraping ? '🚀 Scraping...' : '🚀 Start Scraping' }}
        </button>
      </aside>

      <main class="results-area">
        <div v-if="scraping" class="loader">
          <p>🔍 Scraping data for "{{ keyword }}"...</p>
          <div class="progress-bar">
            <div class="progress" :style="{ width: progress + '%' }"></div>
          </div>
        </div>

        <div v-if="error" class="error-message">
          <p>❌ {{ error }}</p>
        </div>

        <div v-if="results.length > 0">
          <div class="summary-stats">
            <h3>📊 Summary Statistics</h3>
            <div class="stats-grid">
              <div class="stat-card">
                <h4>Total Reels</h4>
                <p>{{ stats.total_reels }}</p>
              </div>
              <div class="stat-card">
                <h4>Promotional</h4>
                <p>{{ stats.promotional_reels }}</p>
              </div>
              <div class="stat-card">
                <h4>Avg Engagement</h4>
                <p>{{ stats.avg_engagement_rate }}%</p>
              </div>
              <div class="stat-card">
                <h4>Avg Likes</h4>
                <p>{{ Math.round(stats.avg_likes) }}</p>
              </div>
            </div>
          </div>

          <div class="filters">
            <div class="form-group">
              <label for="contentFilter">Content Type</label>
              <select id="contentFilter" v-model="contentFilter">
                <option>All</option>
                <option>Promotional Only</option>
                <option>Organic Only</option>
              </select>
            </div>
            <div class="form-group">
              <label for="searchText">Search in Results</label>
              <input type="text" id="searchText" v-model="searchText" placeholder="Search captions, usernames..." />
            </div>
          </div>

          <div class="results-table">
            <h3>📋 Scraped Results</h3>
            <table>
              <thead>
                <tr>
                  <th>Username</th>
                  <th>Caption</th>
                  <th>Likes</th>
                  <th>Views</th>
                  <th>Engagement %</th>
                  <th>Promo</th>
                  <th>Date</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="reel in filteredResults" :key="reel.video_url">
                  <td>{{ reel.username }}</td>
                  <td>{{ reel.caption.slice(0, 100) }}...</td>
                  <td>{{ reel.likes_count }}</td>
                  <td>{{ reel.views_count }}</td>
                  <td>{{ reel.engagement_rate }}</td>
                  <td>{{ reel.is_promotional ? '✅' : '❌' }}</td>
                  <td>{{ new Date(reel.upload_date).toLocaleDateString() }}</td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="analytics-section">
            <h3>📈 Analytics & Visualizations</h3>
            <div class="chart-tabs">
              <button @click="activeChart = 'engagement'" :class="{ active: activeChart === 'engagement' }">Engagement Analysis</button>
              <button @click="activeChart = 'content'" :class="{ active: activeChart === 'content' }">Content Breakdown</button>
              <button @click="activeChart = 'trend'" :class="{ active: activeChart === 'trend' }">Trend Analysis</button>
            </div>
            <div class="chart-container">
              <v-chart v-if="activeChart === 'engagement'" :option="engagementChartOptions" autoresize />
              <v-chart v-if="activeChart === 'content'" :option="contentChartOptions" autoresize />
              <v-chart v-if="activeChart === 'trend'" :option="trendChartOptions" autoresize />
            </div>
          </div>

          <div class="export-section">
            <h3>💾 Export Data</h3>
            <button @click="exportCSV">📊 Export as CSV</button>
            <button @click="exportExcel">📈 Export as Excel</button>
          </div>
        </div>
        <div v-else-if="!scraping && !error" class="no-results">
          <p>Enter a keyword and start scraping to see results.</p>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import Papa from 'papaparse';
import * as XLSX from 'xlsx';

const keyword = ref('');
const limit = ref(50);
const scraping = ref(false);
const progress = ref(0);
const theme = ref('light');

function toggleTheme() {
  theme.value = theme.value === 'light' ? 'dark' : 'light';
}
const results = ref([]);
const stats = ref({});
const error = ref(null);

const contentFilter = ref('All');
const searchText = ref('');
const activeChart = ref('engagement');

const engagementChartOptions = computed(() => {
  const topReels = [...filteredResults.value].sort((a, b) => b.engagement_rate - a.engagement_rate).slice(0, 15);
  return {
    backgroundColor: 'transparent',
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: topReels.map(r => r.username),
      axisLabel: { interval: 0, rotate: 30, color: theme.value === 'dark' ? '#fff' : '#333' }
    },
    yAxis: { type: 'value', name: 'Engagement Rate (%)', nameTextStyle: { color: theme.value === 'dark' ? '#fff' : '#333' }, axisLabel: { color: theme.value === 'dark' ? '#fff' : '#333' } },
    series: [{
      data: topReels.map(r => r.engagement_rate),
      type: 'bar',
      itemStyle: { color: theme.value === 'dark' ? '#FF8A8A' : '#FF6B6B' }
    }]
  };
});

const contentChartOptions = computed(() => {
  const promotionalCount = filteredResults.value.filter(r => r.is_promotional).length;
  const organicCount = filteredResults.value.length - promotionalCount;
  return {
    backgroundColor: 'transparent',
    tooltip: { trigger: 'item' },
    legend: { top: '5%', left: 'center', textStyle: { color: theme.value === 'dark' ? '#fff' : '#333' } },
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      avoidLabelOverlap: false,
      label: { show: false },
      data: [
        { value: promotionalCount, name: 'Promotional' },
        { value: organicCount, name: 'Organic' }
      ],
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }]
  };
});

const trendChartOptions = computed(() => {
  const dailyStats = filteredResults.value.reduce((acc, reel) => {
    const date = new Date(reel.upload_date).toISOString().split('T')[0];
    if (!acc[date]) {
      acc[date] = { likes: 0, views: 0, count: 0 };
    }
    acc[date].likes += reel.likes_count;
    acc[date].views += reel.views_count;
    acc[date].count++;
    return acc;
  }, {});

  const dates = Object.keys(dailyStats).sort();

  return {
    backgroundColor: 'transparent',
    tooltip: { trigger: 'axis' },
    xAxis: { type: 'category', data: dates, axisLabel: { color: theme.value === 'dark' ? '#fff' : '#333' } },
    yAxis: { type: 'value', axisLabel: { color: theme.value === 'dark' ? '#fff' : '#333' } },
    legend: { data: ['Likes', 'Views'], textStyle: { color: theme.value === 'dark' ? '#fff' : '#333' } },
    series: [
      {
        name: 'Likes',
        type: 'line',
        data: dates.map(date => dailyStats[date].likes),
        smooth: true,
      },
      {
        name: 'Views',
        type: 'line',
        data: dates.map(date => dailyStats[date].views),
        smooth: true,
      }
    ]
  };
});

const filteredResults = computed(() => {
  let filtered = results.value;

  if (contentFilter.value === 'Promotional Only') {
    filtered = filtered.filter(reel => reel.is_promotional);
  } else if (contentFilter.value === 'Organic Only') {
    filtered = filtered.filter(reel => !reel.is_promotional);
  }

  if (searchText.value) {
    const searchLower = searchText.value.toLowerCase();
    filtered = filtered.filter(reel =>
      reel.caption.toLowerCase().includes(searchLower) ||
      reel.username.toLowerCase().includes(searchLower)
    );
  }

  return filtered;
});

async function startScraping() {
  scraping.value = true;
  error.value = null;
  results.value = [];
  stats.value = {};
  progress.value = 0;

  try {
    // Simulate progress
    const interval = setInterval(() => {
      if (progress.value < 90) {
        progress.value += 10;
      }
    }, 500);

    const response = await $fetch(`/api/scrap?tag=${keyword.value}&limit=${limit.value}`);

    clearInterval(interval);
    progress.value = 100;

    if (response.data && response.data.length > 0) {
      const processResponse = await $fetch('/api/process', {
        method: 'POST',
        body: { reels: response.data },
      });
      results.value = processResponse.processed_data;
      stats.value = processResponse.statistics;
    } else {
      error.value = 'No results found for this keyword.';
    }
  } catch (err) {
    error.value = `Error during scraping: ${err.data?.message || err.message}`;
  } finally {
    scraping.value = false;
  }
}

function exportCSV() {
  const csv = Papa.unparse(filteredResults.value);
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.setAttribute('download', 'reels.csv');
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
}

function exportExcel() {
  const worksheet = XLSX.utils.json_to_sheet(filteredResults.value);
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, 'Reels');
  XLSX.writeFile(workbook, 'reels.xlsx');
}
</script>

<style scoped>
.container {
  font-family: sans-serif;
  padding: 2rem;
  background-color: #f7fafc;
  color: #2d3748;
  transition: background-color 0.3s, color 0.3s;
}

.container.dark {
  background-color: #1a202c;
  color: #e2e8f0;
}

.theme-toggle {
  position: fixed;
  top: 1rem;
  right: 1rem;
  z-index: 1000;
  background: var(--surface-color);
  border: 1px solid var(--border-color);
  border-radius: 50%;
  width: 3rem;
  height: 3rem;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 1.5rem;
}

:root {
  --surface-color: white;
  --border-color: #e2e8f0;
  --text-color: #2d3748;
}

.dark {
  --surface-color: #2d3748;
  --border-color: #4a5568;
  --text-color: #e2e8f0;
}

.sidebar, .results-area > div, .filters, .analytics-section, .export-section, .no-results {
  background-color: var(--surface-color);
  color: var(--text-color);
  border: 1px solid var(--border-color);
}

.main-header {
  text-align: center;
  margin-bottom: 2rem;
}

.main-content {
  display: flex;
  gap: 2rem;
}

.sidebar {
  width: 25%;
  background: white;
  padding: 1.5rem;
  border-radius: 0.75rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.form-group {
  margin-bottom: 1rem;
}

.scrape-button {
  width: 100%;
  padding: 0.75rem;
  background-color: #ff6b6b;
  color: white;
  border: none;
  border-radius: 0.5rem;
  cursor: pointer;
  font-weight: 600;
}

.scrape-button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.results-area {
  width: 75%;
}

.loader {
  text-align: center;
  padding: 2rem;
}

.progress-bar {
  width: 100%;
  background-color: #e2e8f0;
  border-radius: 0.5rem;
  margin-top: 1rem;
}

.progress {
  height: 1rem;
  background-color: #ff6b6b;
  border-radius: 0.5rem;
  transition: width 0.3s ease;
}

.error-message {
  color: #e53e3e;
  background-color: #fff5f5;
  padding: 1rem;
  border-radius: 0.5rem;
  margin-bottom: 1rem;
}

.summary-stats, .results-table {
  background: white;
  padding: 1.5rem;
  border-radius: 0.75rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  margin-bottom: 1rem;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1rem;
}

.filters {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
  background: white;
  padding: 1.5rem;
  border-radius: 0.75rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.stat-card {
  text-align: center;
}

.analytics-section {
  background: white;
  padding: 1.5rem;
  border-radius: 0.75rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  margin-top: 1rem;
}

.chart-tabs {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
}

.chart-tabs button {
  padding: 0.5rem 1rem;
  border: 1px solid #e2e8f0;
  background: transparent;
  cursor: pointer;
  border-radius: 0.5rem;
}

.chart-tabs button.active {
  background-color: #ff6b6b;
  color: white;
  border-color: #ff6b6b;
}

.chart-container {
  height: 400px;
}

.export-section {
  background: white;
  padding: 1.5rem;
  border-radius: 0.75rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  margin-top: 1rem;
  display: flex;
  gap: 1rem;
  align-items: center;
}

.export-section button {
  padding: 0.75rem 1.5rem;
  border: none;
  background-color: #38a169;
  color: white;
  border-radius: 0.5rem;
  cursor: pointer;
  font-weight: 600;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  padding: 0.75rem;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

th {
  font-weight: 600;
}

.no-results {
  text-align: center;
  padding: 2rem;
  background: white;
  border-radius: 0.75rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
</style>
