# Allowed actionable-item vectors

Every actionable item must be filed under exactly one vector from this list.
The state subdirectory name is the vector slugified: lowercase, spaces and any
non-alphanumeric run replaced by a single hyphen (e.g. `human resources` →
`state/human-resources`, `research and development` → `state/research-and-development`).
Pass the human-readable vector name to `scripts/triage.py slot --vector "..."`
and it returns the correct slug — do not hand-roll the slug.

Pick the single most precise vector. If an item plausibly fits several, choose
the most specific one and use cross-links (see SKILL.md) to connect it to the
adjacent vectors rather than duplicating the file.

product
engineering
marketing
sales
support
legal
compliance
finance
fundraising
operations
strategy
analytics
data
design
research
human resources
recruiting
talent acquisition
people operations
customer success
partnerships
business development
procurement
security
information technology
devops
infrastructure
quality assurance
growth
public relations
communications
content
community
localization
administration
risk
audit
investor relations
corporate development
innovation
training
learning and development
implementation
onboarding
account management
revenue operations
sales operations
marketing operations
product operations
field operations
supply chain
logistics
sustainability
government relations
public policy
customer experience
customer operations
technical support
solutions engineering
sales engineering
professional services
consulting
program management
project management
portfolio management
enterprise architecture
business intelligence
data science
machine learning
artificial intelligence
research and development
quality control
site reliability engineering
platform engineering
cloud engineering
network engineering
systems administration
database administration
cybersecurity
privacy
fraud prevention
trust and safety
internal operations
workplace operations
facilities
real estate
vendor management
knowledge management
documentation
technical writing
developer relations
developer experience
evangelism
creative
brand
social media
performance marketing
demand generation
product marketing
field marketing
communications operations
event management
customer marketing
partner management
channel sales
inside sales
enterprise sales
commercial operations
business operations
financial planning and analysis
treasury
accounting
tax
payroll
internal audit
investments
venture capital
mergers and acquisitions
strategy and operations
transformation
change management
organizational development
employee experience
compensation and benefits
workforce planning
talent management
executive operations
chief of staff
board relations
ethics
governance
regulatory affairs
policy
economic development
international expansion
market intelligence
competitive intelligence
sourcing
manufacturing
production
inventory management
fulfillment
distribution
transportation
procurement operations
service delivery
customer care
member success
partner success
implementation operations
technical account management
solutions architecture
enterprise applications
business systems
automation
process improvement
operational excellence
reliability engineering
incident response
disaster recovery
business continuity
environmental health and safety
sustainability operations
accessibility
inclusion and diversity
philanthropy
corporate social responsibility
open source
standards
innovation labs
incubation
venture studio
monetization
pricing
revenue management
subscription operations
billing
collections
cash management
