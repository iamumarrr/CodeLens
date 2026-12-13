"""Git operations without invoking a shell."""
import os
import re
import subprocess

class RepoManager:
    """Handle GitHub cloning and updates."""
    @staticmethod
    def run(*args):
        """Run Git with bounded duration and no credential prompt."""
        try:
            return subprocess.run(['git',*map(str,args)],check=True,capture_output=True,text=True,timeout=120,env={**os.environ,'GIT_TERMINAL_PROMPT':'0'}).stdout
        except (OSError, subprocess.SubprocessError) as exc:
            raise ValueError(f'Git operation failed: {getattr(exc,"stderr",None) or exc}') from exc

    def clone(self,url,target):
        """Clone a validated HTTPS GitHub URL."""
        if not re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+/?',url):
            raise ValueError('Expected HTTPS GitHub repository URL')
        return self.run('clone','--',url,target)

    def pull(self,target):
        """Update without automatic merge commits."""
        return self.run('-C',target,'pull','--ff-only')

    def branches(self,target):
        """List local and remote branches."""
        return self.run('-C',target,'branch','-a')
