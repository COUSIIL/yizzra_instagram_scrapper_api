// nuxt-app/server/utils/data_processor.js

function calculateEngagementMetrics(reel) {
  reel.engagement_rate = parseFloat(((reel.likes_count / (reel.views_count + 1)) * 100).toFixed(2));
  reel.like_view_ratio = parseFloat((reel.likes_count / (reel.views_count + 1)).toFixed(4));

  if (reel.engagement_rate >= 6) {
    reel.engagement_tier = 'Viral';
  } else if (reel.engagement_rate >= 3) {
    reel.engagement_tier = 'High';
  } else if (reel.engagement_rate >= 1) {
    reel.engagement_tier = 'Medium';
  } else {
    reel.engagement_tier = 'Low';
  }
}

function convertDataTypes(reel) {
  reel.likes_count = parseInt(reel.likes_count, 10) || 0;
  reel.views_count = parseInt(reel.views_count, 10) || 0;
  reel.duration = parseInt(reel.duration, 10) || 0;
  reel.upload_date = new Date(reel.upload_date);
  reel.is_promotional = !!reel.is_promotional;
}

export function processReelData(reelData) {
  if (!reelData || reelData.length === 0) {
    return [];
  }

  return reelData.map(reel => {
    const newReel = { ...reel };
    calculateEngagementMetrics(newReel);
    convertDataTypes(newReel);
    newReel.hashtags = Array.isArray(newReel.hashtags) ? newReel.hashtags.join(', ') : '';
    return newReel;
  });
}

export function filterReelsByEngagement(reels, minLikes = 0, minViews = 0, minEngagementRate = 0.0) {
  return reels.filter(reel =>
    reel.likes_count >= minLikes &&
    reel.views_count >= minViews &&
    reel.engagement_rate >= minEngagementRate
  );
}

export function getTopPerformingReels(reels, topN = 10, metric = 'engagement_rate') {
  const validMetrics = ['likes_count', 'views_count', 'engagement_rate', 'like_view_ratio'];
  const sortMetric = validMetrics.includes(metric) ? metric : 'engagement_rate';

  return [...reels]
    .sort((a, b) => b[sortMetric] - a[sortMetric])
    .slice(0, topN);
}

export function calculateEngagementStatistics(reels) {
  if (reels.length === 0) {
    return {};
  }

  const totalReels = reels.length;
  const promotionalReels = reels.filter(reel => reel.is_promotional).length;
  const avgLikes = reels.reduce((sum, reel) => sum + reel.likes_count, 0) / totalReels;
  const avgViews = reels.reduce((sum, reel) => sum + reel.views_count, 0) / totalReels;
  const avgEngagementRate = reels.reduce((sum, reel) => sum + reel.engagement_rate, 0) / totalReels;

  const allHashtags = reels.flatMap(reel => reel.hashtags.split(', ').filter(Boolean));
  const hashtagCounts = allHashtags.reduce((counts, tag) => {
    counts[tag] = (counts[tag] || 0) + 1;
    return counts;
  }, {});

  const topHashtags = Object.entries(hashtagCounts)
    .sort(([, a], [, b]) => b - a)
    .slice(0, 10);

  const engagementDistribution = reels.reduce((dist, reel) => {
    dist[reel.engagement_tier] = (dist[reel.engagement_tier] || 0) + 1;
    return dist;
  }, {});

  const uploadDates = reels.map(reel => reel.upload_date);

  return {
    total_reels: totalReels,
    promotional_reels: promotionalReels,
    avg_likes: parseFloat(avgLikes.toFixed(2)),
    avg_views: parseFloat(avgViews.toFixed(2)),
    avg_engagement_rate: parseFloat(avgEngagementRate.toFixed(2)),
    top_hashtags: topHashtags,
    engagement_distribution: engagementDistribution,
    date_range: {
      earliest: new Date(Math.min(...uploadDates)),
      latest: new Date(Math.max(...uploadDates)),
    },
  };
}
