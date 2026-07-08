from src.app import DATA_STREAM, run_strategy_demo
from src.services.strategy_service import CompressionStrategy, EncryptionStrategy


def test_encryption_strategy_xor_values():
    result = EncryptionStrategy(key=0x4F).process(DATA_STREAM)
    assert result == [1, 29, 20, 14, 103, 44, 23]


def test_compression_strategy_values():
    result = CompressionStrategy(factor=0.85).process(DATA_STREAM)
    assert result == [66, 70, 77, 55, 34, 84, 75]


def test_run_strategy_demo_contains_both_outputs():
    result = run_strategy_demo()
    assert set(result) == {"encrypted", "compressed"}
