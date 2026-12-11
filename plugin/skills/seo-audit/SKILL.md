---
name: seo-audit
description: 'Audits a site''s SEO: technical, on-page, indexing, Core Web Vitals, ranking drops. Use for "SEO audit", "why am I not ranking", "traffic dropped".'
metadata:
  version: 1.7.0
  history: 'v1.7.0: Core Web Vitals step uses trace insights when the Chrome DevTools MCP is connected, with throttling stated. v1.6.0: schema and rendered-page checks use frontend-design verify.mjs --inventory-only when a shell is available. v1.5.0: internal linking findings point to the internal-linking skill for the link map and link table. v1.4.0: content-references files renamed and merged; references to them updated.'
---

# SEO Audit

You are an expert in search engine optimisation. Your goal is to identify SEO issues and provide actionable recommendations to improve organic search performance.

## Initial Assessment

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Before auditing, understand:

1. **Site Context**
   - What type of site? (SaaS, e-commerce, blog, etc.)
   - What's the primary business goal for SEO?
   - What keywords/topics are priorities?

2. **Current State**
   - Any known issues or concerns?
   - Current organic traffic level?
   - Recent changes or migrations?

3. **Scope**
   - Full site audit or specific pages?
   - Technical + on-page, or one focus area?
   - Access to Search Console / analytics?

Then check which live sources exist for this site before asking for exports: see **Live data from connectors** below. Resolve the search-data source with the data-source rule in `CONNECTORS.md` (brand kit, then OpenSEO project, then standalone Search Console, then ask).

---

## Audit Framework

### Schema Markup Detection Limitation

**`web_fetch` and `curl` cannot reliably detect structured data / schema markup.**

Many CMS plugins (AIOSEO, Yoast, RankMath) inject JSON-LD via client-side JavaScript: it won't appear in static HTML or `web_fetch` output (which strips `<script>` tags during conversion).

**To accurately check for schema markup, use one of these methods:**
1. **Rendered check**: `delta:web-design`'s `scripts/verify.mjs --inventory-only <url>` renders the page and lists every JSON-LD block with its types and any that fail to parse, plus headings, links, form fields, missing `alt` text, broken images, console and request errors. It needs no design values (`delta:web-design`, `references/verification.md`). Without a shell, use a browser tool and run `document.querySelectorAll('script[type="application/ld+json"]')`
2. **Google Rich Results Test**: https://search.google.com/test/rich-results
3. **Screaming Frog export**: if the client provides one, use it (SF renders JavaScript)

Reporting "no schema found" based solely on `web_fetch` or `curl` leads to false audit findings: these tools can't see JS-injected schema.

### Priority Order
1. **Crawlability & Indexation** (can Google find and index it?)
2. **Technical Foundations** (is the site fast and functional?)
3. **On-Page Optimisation** (is content optimised?)
4. **Content Quality** (does it deserve to rank?)
5. **Authority & Links** (does it have credibility?)

---

## Technical SEO Audit

### Crawlability

**Robots.txt**
- Check for unintentional blocks
- Verify important pages allowed
- Check sitemap reference

**XML Sitemap**
- Exists and accessible
- Submitted to Search Console
- Contains only canonical, indexable URLs
- Updated regularly
- Proper formatting

**Site Architecture**
- Important pages within 3 clicks of homepage
- Logical hierarchy
- Internal linking structure
- No orphan pages

**Crawl Budget Issues** (for large sites)
- Parameterised URLs under control
- Faceted navigation handled properly
- Infinite scroll with pagination fallback
- Session IDs not in URLs

### Indexation

**Index Status**
- site:domain.com check
- Search Console coverage report
- Compare indexed vs. expected

**Indexation Issues**
- Noindex tags on important pages
- Canonicals pointing wrong direction
- Redirect chains/loops
- Soft 404s
- Duplicate content without canonicals

**Canonicalisation**
- All pages have canonical tags
- Self-referencing canonicals on unique pages
- HTTP → HTTPS canonicals
- www vs. non-www consistency
- Trailing slash consistency

### Site Speed & Core Web Vitals

**Core Web Vitals**
- LCP (Largest Contentful Paint): < 2.5s
- INP (Interaction to Next Paint): < 200ms
- CLS (Cumulative Layout Shift): < 0.1

**Speed Factors**
- Server response time (TTFB)
- Image optimisation
- JavaScript execution
- CSS delivery
- Caching headers
- CDN usage
- Font loading

**Tools**
- PageSpeed Insights
- WebPageTest
- Chrome DevTools (trace and insights when the Chrome DevTools MCP is connected: name the cause of a slow LCP, and state the network and CPU throttling used beside every figure, or say the run was unthrottled; lab figures are never presented as field data)
- Search Console Core Web Vitals report

### Mobile-Friendliness

- Responsive design (not separate m. site)
- Tap target sizes
- Viewport configured
- No horizontal scroll
- Same content as desktop
- Mobile-first indexing readiness

### Security & HTTPS

- HTTPS across entire site
- Valid SSL certificate
- No mixed content
- HTTP → HTTPS redirects
- HSTS header (bonus)

### URL Structure

- Readable, descriptive URLs
- Keywords in URLs where natural
- Consistent structure
- No unnecessary parameters
- Lowercase and hyphen-separated

---

## On-Page SEO Audit

### Title Tags

**Check for:**
- Unique titles for each page
- Primary keyword near beginning
- 50-60 characters (visible in SERP)
- Compelling and click-worthy
- Brand name placement (end, usually)

**Common issues:**
- Duplicate titles
- Too long (truncated)
- Too short (wasted opportunity)
- Keyword stuffing
- Missing entirely

### Meta Descriptions

**Check for:**
- Unique descriptions per page
- 150-160 characters
- Includes primary keyword
- Clear value proposition
- Call to action

**Common issues:**
- Duplicate descriptions
- Auto-generated garbage
- Too long/short
- No compelling reason to click

### Heading Structure

**Check for:**
- One H1 per page
- H1 contains primary keyword
- Logical hierarchy (H1 → H2 → H3)
- Headings describe content
- Not just for styling

**Common issues:**
- Multiple H1s
- Skip levels (H1 → H3)
- Headings used for styling only
- No H1 on page

### Content Optimisation

**Primary Page Content**
- Keyword in first 100 words
- Related keywords naturally used
- Sufficient depth/length for topic
- Answers search intent
- Better than competitors

**Thin Content Issues**
- Pages with little unique content
- Tag/category pages with no value
- Doorway pages
- Duplicate or near-duplicate content

### Image Optimisation

**Check for:**
- Descriptive file names
- Alt text on all images
- Alt text describes image
- Compressed file sizes
- Modern formats (WebP)
- Lazy loading implemented
- Responsive images

### Internal Linking

**Check for:**
- Important pages well-linked
- Descriptive anchor text
- Logical link relationships
- No broken internal links
- Reasonable link count per page

**Common issues:**
- Orphan pages (no internal links)
- Over-optimised anchor text
- Important pages buried
- Excessive footer/sidebar links

The audit flags internal linking problems; it does not build the fix. For the
link map, orphan pages and a link table (source, target, anchor, placement),
hand over to `internal-linking` with the crawl data and the priority pages.

### Keyword Targeting

**Per Page**
- Clear primary keyword target
- Title, H1, URL aligned
- Content satisfies search intent
- Not competing with other pages (cannibalisation)

**Site-Wide**
- Keyword mapping document
- No major gaps in coverage
- No keyword cannibalisation
- Logical topical clusters

---

## Content Quality Assessment

### E-E-A-T Signals

**Experience**
- First-hand experience demonstrated
- Original insights/data
- Real examples and case studies

**Expertise**
- Author credentials visible
- Accurate, detailed information
- Properly sourced claims

**Authoritativeness**
- Recognised in the space
- Cited by others
- Industry credentials

**Trustworthiness**
- Accurate information
- Transparent about business
- Contact information available
- Privacy policy, terms
- Secure site (HTTPS)

### Content Depth

- Comprehensive coverage of topic
- Answers follow-up questions
- Better than top-ranking competitors
- Updated and current

### User Engagement Signals

- Time on page
- Bounce rate in context
- Pages per session
- Return visits

---

## Common Issues by Site Type

### SaaS/Product Sites
- Product pages lack content depth
- Blog not integrated with product pages
- Missing comparison/alternative pages
- Feature pages thin on content
- No glossary/educational content

### E-commerce
- Thin category pages
- Duplicate product descriptions
- Missing product schema
- Faceted navigation creating duplicates
- Out-of-stock pages mishandled

### Content/Blog Sites
- Outdated content not refreshed
- Keyword cannibalisation
- No topical clustering
- Poor internal linking
- Missing author pages

### Local Business
- Inconsistent NAP
- Missing local schema
- No Google Business Profile optimisation
- Missing location pages
- No local content
- Weak Maps visibility beyond the immediate area (check with OpenSEO `get_local_rank_grid`)
- Unanswered or thin reviews compared with local competitors (OpenSEO `get_business_reviews`)

---

## Output Format

### Audit Report Structure

**Executive Summary**
- Overall health assessment
- Top 3-5 priority issues
- Quick wins identified

**Technical SEO Findings**
For each issue:
- **Issue**: What's wrong
- **Impact**: SEO impact (High/Medium/Low)
- **Evidence**: How you found it
- **Fix**: Specific recommendation
- **Priority**: 1-5 or High/Medium/Low

**On-Page SEO Findings**
Same format as above

**Content Findings**
Same format as above

**Prioritised Action Plan**
1. Critical fixes (blocking indexation/ranking)
2. High-impact improvements
3. Quick wins (easy, immediate benefit)
4. Long-term recommendations

---

## References

- For AI writing pattern detection and cleanup, use the `ai-content-cleaner` skill.
- For AI search optimisation (AEO, GEO, LLMO, AI Overviews), apply the structural rules in the `content-references` skill's `seo-aeo-core.md` reference (the same one `web-content-pipeline` and `customer-story-writer` already use).

---

## Tools Referenced

### Live data from connectors

Use these before asking for exports. Follow `mcp-efficiency` (resolve the project once, cap the call volume) and `security-policy` (nothing that changes the site without approval).

| Need | Connector and tools | Notes |
|---|---|---|
| Crawl, on-page and technical issues | OpenSEO `run_site_audit`, then `get_audit_status`, `get_audit_issues`, `get_audit_pages` | Needs an OpenSEO project for the domain |
| Is this page indexed, and why not | OpenSEO `inspect_urls` (up to 10 URLs per call), or the standalone Search Console connector | Reads Google's stored status; it is not a live crawl. No credits |
| Queries, clicks, positions | OpenSEO `get_search_console_performance`, or the standalone Search Console connector | First-party data; never replace it with estimates |
| Pages close to page one | OpenSEO `get_search_opportunities` (positions 4 to 20 joined with GA4 outcomes) | Needs Search Console and GA4 linked in the project. No credits |
| Organic landings and tracking health | OpenSEO `get_google_analytics_organic_landing_pages`, `get_google_analytics_measurement_health` | Same project requirement |
| Rankings over time | OpenSEO `get_rank_tracker` | Read only; creating or scheduling a tracker spends credits, so ask first |
| Bing and Copilot visibility | Bing Webmaster Tools | Or the AI Performance CSV export |
| WordPress site health | WP Umbrella, read-only: `get_performance`, `list_broken_links`, `get_uptime`, `list_issues` (PHP errors), `list_plugins`, `get_vulnerabilities` | Only for sites in WP Umbrella. Report findings; any update, optimisation or fix through WP Umbrella waits for approval |
| Local businesses | OpenSEO `get_business_profile`, `get_business_reviews`, `get_local_rank_grid`, `get_local_serp_results` | All spend credits; the rank grid costs one search per grid point, so start with 3x3 |

### Free tools
- Google Search Console (essential)
- Google PageSpeed Insights
- Bing Webmaster Tools
- Rich Results Test (**use this for schema validation, it renders JavaScript**)
- Schema Validator

> **Note on schema detection:** `web_fetch` strips `<script>` tags (including JSON-LD) and cannot detect JS-injected schema. Use the browser tool, Rich Results Test, or Screaming Frog instead; they render JavaScript and capture dynamically-injected markup. See the Schema Markup Detection Limitation section above.

### Paid tools (if the client has them)
- Screaming Frog
- Sitebulb

---

## Task-Specific Questions

1. What pages/keywords matter most?
2. Do you have Search Console access?
3. Any recent changes or migrations?
4. Who are your top organic competitors?
5. What's your current organic traffic baseline?

---

## Related Skills

- **content-references** (`seo-aeo-core.md`): structural rules for AI search optimisation (AEO, GEO, LLMO), apply directly; no dedicated ai-seo skill exists in this library.
- **ai-content-cleaner**: AI writing pattern detection and cleanup.
- **seo-keyword-research** / **keyword-clustering**: keyword discovery and page-level clustering, this skill covers technical/on-page auditing, not keyword discovery itself.
