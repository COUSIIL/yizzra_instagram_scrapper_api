// nuxt-app/server/api/scrap.get.js
import { scrapeInstagramReels } from '../utils/scraper';

export default defineEventHandler((event) => {
  const query = getQuery(event);
  const tag = query.tag;
  const limit = parseInt(query.limit, 10) || 50;

  if (!tag) {
    throw createError({
      statusCode: 400,
      statusMessage: 'Missing required parameter: tag',
    });
  }

  const results = scrapeInstagramReels(tag, limit);

  return {
    status: 'ok',
    count: results.length,
    data: results,
  };
});
