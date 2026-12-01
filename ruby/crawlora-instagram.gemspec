require_relative "lib/crawlora/instagram/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-instagram"
  spec.version = Crawlora::Instagram::VERSION
  spec.summary = "Instagram API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Instagram API. Access public profile, post, comment, and Reels data. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-instagram", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-instagram/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
