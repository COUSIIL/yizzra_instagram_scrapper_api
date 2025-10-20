// nuxt-app/server/api/process.post.js
import { processReelData, calculateEngagementStatistics } from '../utils/data_processor';

export default defineEventHandler(async (event) => {
  const body = await readBody(event);

  if (!body || !Array.isArray(body.reels)) {
    throw createError({
      statusCode: 400,
      statusMessage: 'Missing or invalid "reels" key in JSON payload',
    });
  }

  const processedData = processReelData(body.reels);
  const statistics = calculateEngagementStatistics(processedData);

  return {
    status: 'ok',
    statistics,
    processed_data: processedData,
  };
});
