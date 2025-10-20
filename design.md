# Instagram Reels Scraper - Design System

## Design Philosophy

### Visual Language
- **Minimalist Aesthetic**: Clean, uncluttered interface focusing on functionality
- **Data-First Design**: Information hierarchy that prioritizes scraped content
- **Professional Tone**: Business-appropriate color scheme and typography
- **Responsive Layout**: Seamless experience across desktop and mobile devices

### Color Palette
- **Primary**: Deep charcoal (#2D3748) for headers and primary text
- **Secondary**: Warm gray (#718096) for secondary text and borders
- **Accent**: Vibrant coral (#FF6B6B) for call-to-action buttons and highlights
- **Success**: Forest green (#38A169) for completion states
- **Background**: Clean white (#FFFFFF) with subtle gray tones (#F7FAFC)

### Typography
- **Display Font**: "Inter" - Modern, clean sans-serif for headings
- **Body Font**: "Inter" - Consistent typography system
- **Monospace**: "JetBrains Mono" - For data display and code snippets
- **Font Sizes**: 
  - H1: 2.5rem (40px) for main title
  - H2: 1.875rem (30px) for section headers
  - Body: 1rem (16px) for readable content
  - Small: 0.875rem (14px) for metadata

## Visual Effects & Animation

### Used Libraries
- **Anime.js**: Smooth micro-interactions and button animations
- **ECharts.js**: Interactive data visualizations and engagement charts
- **Splide.js**: Thumbnail carousel for video previews
- **p5.js**: Subtle background particle effects for visual interest

### Effect Implementation

#### Header Background Effect
- **Liquid Metal Displacement**: Subtle animated background using p5.js
- **Color Flow**: Gentle gradient animation with coral and gray tones
- **Performance**: Lightweight shader effect that doesn't impact scraping performance

#### Text Effects
- **Color Cycling Emphasis**: Key metrics and numbers with subtle color transitions
- **Split-by-letter Stagger**: Animated reveal of section headers
- **Gradient Text Animation**: Main title with flowing gradient effect

#### Interactive Elements
- **3D Tilt Buttons**: Subtle perspective shift on hover using Anime.js
- **Shadow Expansion**: Cards lift with expanding shadows on interaction
- **Smooth Transitions**: 200ms easing for all state changes
- **Loading States**: Animated progress indicators during scraping

#### Data Visualization
- **Chart Animations**: Smooth data entry animations in ECharts
- **Hover Effects**: Interactive tooltips with fade-in transitions
- **Color Transitions**: Dynamic color changes based on engagement levels

## Layout & Structure

### Grid System
- **Container**: Max-width 1200px with responsive padding
- **Columns**: 12-column grid with flexible breakpoints
- **Spacing**: 8px base unit with consistent vertical rhythm
- **Cards**: Rounded corners (8px) with subtle shadows

### Component Hierarchy
1. **Header**: Fixed navigation with dark mode toggle
2. **Hero Section**: Keyword input with animated background
3. **Progress Area**: Real-time scraping status
4. **Results Dashboard**: Data table with filtering options
5. **Analytics Section**: Charts and summary statistics
6. **Footer**: Export options and copyright

### Responsive Breakpoints
- **Mobile**: 320px - 768px (single column layout)
- **Tablet**: 768px - 1024px (two column layout)
- **Desktop**: 1024px+ (three column layout)

## Dark Mode Theme

### Color Adjustments
- **Background**: Deep charcoal (#1A202C)
- **Surface**: Darker gray (#2D3748) for cards
- **Text**: Light gray (#E2E8F0) for high contrast
- **Accent**: Lighter coral (#FF8A8A) for visibility
- **Borders**: Subtle gray (#4A5568) for definition

### Implementation
- **CSS Custom Properties**: Dynamic theme switching
- **Smooth Transitions**: 300ms ease-in-out for color changes
- **Icon Adaptation**: Toggle icons change based on current theme
- **Chart Themes**: ECharts dark mode configuration

## User Interface Elements

### Buttons
- **Primary**: Coral background with white text
- **Secondary**: Gray outline with charcoal text
- **Danger**: Red background for destructive actions
- **Ghost**: Transparent with colored border

### Form Elements
- **Input Fields**: Clean borders with focus states
- **Dropdowns**: Custom styled with smooth animations
- **Sliders**: Coral accent color with visible handles
- **Toggles**: Smooth sliding animation with color change

### Data Display
- **Table**: Zebra striping with hover states
- **Cards**: Subtle shadows with rounded corners
- **Badges**: Rounded pills with category colors
- **Progress Bars**: Animated fill with percentage display

This design system ensures a cohesive, professional appearance while maintaining excellent usability for the Instagram Reels Scraping functionality.