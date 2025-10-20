// nuxt-app/server/utils/scraper.js

const promotionalKeywords = [
  'sale', 'discount', 'offer', 'deal', 'promo', 'coupon', 'save', 'off',
  'limited time', 'flash sale', 'clearance', 'bargain', 'special offer',
  'shop now', 'buy now', 'order now', 'link in bio', 'swipe up',
  'brand', 'sponsored', 'ad', 'advertisement', 'partnership',
  'affiliate', 'commission', 'code', 'giveaway', 'contest'
];

function isPromotionalContent(caption) {
  if (!caption) {
    return false;
  }
  const captionLower = caption.toLowerCase();
  const keywordMatches = promotionalKeywords.filter(keyword => captionLower.includes(keyword));
  return keywordMatches.length >= 2;
}

function generateMockCaption() {
  const captions = [
    "Amazing fashion finds! 🛍️ Check out these stunning pieces #fashion #style #ootd",
    "New makeup tutorial up! 💄 Get this look with products linked in bio #makeup #beauty",
    "Flash sale alert! 🔥 50% off everything - limited time only! #sale #fashion #deal",
    "Morning routine essentials ☀️ What are your must-haves? #morningroutine #selfcare",
    "Weekend vibes ✨ Shop this look with code WEEKEND20 #weekend #style #discount",
    "Tech gadgets that changed my life! 📱 Full review on my page #tech #gadgets #review",
    "Cozy home setup 🏠 Everything linked in my bio! #home #cozy #interior",
    "Workout motivation! 💪 Gear from @brand - use my code for 15% off #fitness #gym",
    "Skincare routine for glowing skin ✨ Products tagged! #skincare #beauty #glow",
    "Travel essentials! ✈️ Shop my suitcase essentials #travel #essentials #packing"
  ];
  const promotionalAdditions = [
    " Link in bio for details!",
    " Use code SAVE20 for discount!",
    " Limited time offer - shop now!",
    " Swipe up to shop!",
    " Don't miss this deal!"
  ];
  let caption = captions[Math.floor(Math.random() * captions.length)];
  if (Math.random() > 0.6) {
    caption += promotionalAdditions[Math.floor(Math.random() * promotionalAdditions.length)];
  }
  return caption;
}

function generateMockUsername() {
  const prefixes = ['style', 'fashion', 'beauty', 'tech', 'life', 'daily', 'the'];
  const suffixes = ['guru', 'vibes', 'diaries', 'journal', 'addict', 'lover', 'hub'];
  const numbers = ['', '123', 'official', 'daily', 'co'];
  return `@${prefixes[Math.floor(Math.random() * prefixes.length)]}${suffixes[Math.floor(Math.random() * suffixes.length)]}${numbers[Math.floor(Math.random() * numbers.length)]}`;
}

function generateMockDate() {
  const daysBack = Math.floor(Math.random() * 30) + 1;
  const date = new Date();
  date.setDate(date.getDate() - daysBack);
  return date;
}

function extractReelData() {
  const caption = generateMockCaption();
  const hashtags = caption.match(/#\w+/g) || [];
  return {
    video_url: `https://instagram.com/reel/${Math.floor(Math.random() * 9000000000) + 1000000000}`,
    caption,
    username: generateMockUsername(),
    likes_count: Math.floor(Math.random() * 49951) + 50,
    views_count: Math.floor(Math.random() * 499001) + 1000,
    upload_date: generateMockDate(),
    is_promotional: isPromotionalContent(caption),
    thumbnail_url: `https://picsum.photos/seed/${Math.floor(Math.random() * 1000) + 1}/320/180`,
    duration: Math.floor(Math.random() * 46) + 15,
    hashtags,
  };
}

export function scrapeInstagramReels(keyword, limit = 50, filterPromotional = false) {
  console.log(`Searching Instagram Reels for keyword: '${keyword}'`);
  const results = [];
  let foundPromotional = 0;

  for (let i = 0; i < limit; i++) {
    const reelData = extractReelData();
    if (reelData) {
      if (filterPromotional && !reelData.is_promotional) {
        continue;
      }
      if (reelData.is_promotional) {
        foundPromotional++;
      }
      results.push(reelData);
    }
  }

  console.log(`Scraping complete! Found ${results.length} reels (${foundPromotional} promotional)`);
  return results;
}
