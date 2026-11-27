cask "t2decode" do
  version "1.0.8.3"
  sha256 "6ea874d9974c246784a3eed15c64ad8b3ce57baa92a1a3bd6c544d69f59402f4"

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
