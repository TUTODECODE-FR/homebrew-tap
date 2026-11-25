cask "t2decode" do
  version "1.0.8"
  sha256 "98c879622b0cb944a01bc28b70c2c7e171a02d747d80add8fb7381de1e9cb127"

  url "https://github.com/TUTODECODE-FR/T2DECODE/releases/download/v#{version}/T2DECODE-macOS.dmg"
  name "T2DECODE"
  desc "Offline simulator and toolkit for networking and cybersecurity"
  homepage "https://tutodecode.org/"

  livecheck do
    url :url
    strategy :github_latest
  end

  app "T2DECODE.app"

  zap trash: [
    "~/Library/Application Support/org.t2decode.app",
    "~/Library/Preferences/org.t2decode.app.plist",
    "~/Library/Saved Application State/org.t2decode.app.savedState",
  ]
end
