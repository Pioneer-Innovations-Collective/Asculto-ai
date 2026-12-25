from webapp.app import demo_samples, game


def test_curated_demo_samples_resolve():
    assert len(demo_samples.CURATED_SAMPLES) >= 12
    assert len({s.key for s in demo_samples.CURATED_SAMPLES}) == len(demo_samples.CURATED_SAMPLES)
    for sample in demo_samples.CURATED_SAMPLES:
        assert game.resolve_audio_path(sample.sample_id, sample.task, sample.scheme), sample.key


def test_curated_demo_samples_are_diverse():
    samples = demo_samples.CURATED_SAMPLES
    assert {s.category for s in samples} == {"Heart", "Lung", "Mixed"}
    assert {s.gender for s in samples} == {"F", "M"}
    assert len({s.location for s in samples}) >= 8
    assert len({s.label for s in samples}) >= 10
    assert len(demo_samples.BATCH_SAMPLES) >= 4
    assert {s.category for s in demo_samples.BATCH_SAMPLES} == {"Heart", "Lung", "Mixed"}


def test_demo_report_url_targets_matching_manifest():
    sample = demo_samples.DEFAULT_SAMPLE
    assert sample.sample_id in sample.report_url
    assert f"task={sample.task}" in sample.report_url
    assert f"scheme={sample.scheme}" in sample.report_url


def test_lung_normal_examples_use_generic_screening_copy():
    from webapp.app import course

    example = course._pick("lung", "6class", "Normal")
    finding, _ = course.knowledge(example.knowledge_key)
    assert example.knowledge_key == "normal"
    assert "heart-sound" not in finding
