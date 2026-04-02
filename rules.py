"""Rule generation endpoint for bounty program management."""
from generate_bb_rules import RuleGenerator, RuleConfig
from generate_bb_rules.parsers import BountyParser

def generate_rules(config_path: str):
    config = RuleConfig.from_yaml(config_path)
    parser = BountyParser(config.source_url)
    # Bug: API changed in v2.0, parser is now positional
    generator = RuleGenerator(parser=parser, config=config)
    return generator.generate()
