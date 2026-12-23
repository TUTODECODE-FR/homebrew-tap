cask "t2c-phantom" do
  version "2.7.3"
  sha256 "3942463d8910de9f61bf44a865bbd1d60f46139b4226841d89af80fa6e552605"

  url "https://github.com/TUTODECODE-FR/T2C-Phantom/releases/download/v#{version}/T2C-Phantom-macOS-universal.zip"
  name "T2C Phantom"
  desc "Pseudonymous peer network for signed sites (pre-release)"
  homepage "https://tutodecode.org/projets/t2c-phantom/"

  livecheck do
    url "https://github.com/TUTODECODE-FR/T2C-Phantom/releases"
    regex(%r{/tag/v?(\d+(?:\.\d+)+)}i)
    strategy :page_match
  end

  depends_on macos: ">= :high_sierra"

  app "T2C Phantom.app"

  zap trash: [
    "~/Library/Application Support/t2c-peer",
    "~/Library/Preferences/com.wails.t2c-phantom.plist",
    "~/Library/Saved Application State/com.wails.t2c-phantom.savedState",
  ]
end
