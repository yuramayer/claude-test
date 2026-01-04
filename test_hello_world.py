import pytest
from hello_world import hello_world


def test_hello_world_returns_string():
	"""Test that hello_world returns a string"""
	result = hello_world()
	assert isinstance(result, str)


def test_hello_world_returns_correct_message():
	"""Test that hello_world returns 'Hello World'"""
	result = hello_world()
	assert result == 'Hello World'


def test_hello_world_not_empty():
	"""Test that hello_world doesn't return an empty string"""
	result = hello_world()
	assert len(result) > 0
