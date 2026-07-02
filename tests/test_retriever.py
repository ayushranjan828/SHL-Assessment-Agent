from app.rag.retriever import retrieve_assessments


def test_retrieve_java():

    results = retrieve_assessments(
        "Java developer"
    )

    assert isinstance(results, list)


def test_retrieve_personality():

    results = retrieve_assessments(
        "Personality assessment"
    )

    assert isinstance(results, list)


def test_retrieve_leadership():

    results = retrieve_assessments(
        "Leadership"
    )

    assert isinstance(results, list)


def test_empty_query():

    results = retrieve_assessments("")

    assert isinstance(results, list)


def test_unknown_query():

    results = retrieve_assessments(
        "Alien spaceship engineer"
    )

    assert isinstance(results, list)


def test_result_limit():

    results = retrieve_assessments(
        "Software Engineer",
        top_k=5,
    )

    assert len(results) <= 5


def test_metadata_present():

    results = retrieve_assessments(
        "Java"
    )

    if results:

        first = results[0]

        assert "name" in first
        assert "url" in first
        assert "test_type" in first


def test_urls_are_valid():

    results = retrieve_assessments(
        "Java"
    )

    for item in results:

        assert item["url"].startswith(
            "http"
        )


def test_name_not_empty():

    results = retrieve_assessments(
        "Python"
    )

    for item in results:

        assert len(item["name"]) > 0


def test_similarity_search_returns_list():

    results = retrieve_assessments(
        "Communication Skills"
    )

    assert isinstance(results, list)