// tests/index.test.ts
import { mount } from '@vue/test-utils';
import { describe, it, expect } from 'vitest';
import Index from '../pages/index.vue';

describe('Index', () => {
  it('renders the main heading', () => {
    const wrapper = mount(Index);
    expect(wrapper.find('h1').text()).toContain('Instagram Reels Scraper');
  });
});
