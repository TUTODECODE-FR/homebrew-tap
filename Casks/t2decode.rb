cask "t2decode" do
  version "1.0.7"
  sha256 "62a498899acbd7bfebf931bf3bf933e3ecb5a64e48b55c5595a6bdb0189176ef"

  url "https://github.com/TUTODECODE-FR/T2DECODE/releases/download/v#{version}/T2DECODE-macOS.dmg",
      verified: "github.com/TUTODECODE-FR/T2DECODE/"
  name "T2DECODE"
  desc "Offline simulator and toolkit for networking and cybersecurity"
  homepage "https://tutodecode.org/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: ">= :catalina"

  app "T2DECODE.app"

  zap trash: [
    "~/Library/Application Support/org.t2decode.app",
    "~/Library/Preferences/org.t2decode.app.plist",
    "~/Library/Saved Application State/org.t2decode.app.savedState",
  ]
end
