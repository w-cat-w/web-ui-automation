import pytest

class TestExample:
    def test_simple_assertion(self):
        assert True
    
    def test_math_operations(self):
        assert 2 + 2 == 4
        assert 10 - 5 == 5
        assert 3 * 3 == 9
    
    def test_string_operations(self):
        text = "Hello, World!"
        assert "Hello" in text
        assert text.startswith("Hello")
        assert text.endswith("!")
    
    def test_list_operations(self):
        my_list = [1, 2, 3, 4, 5]
        assert len(my_list) == 5
        assert 3 in my_list
        assert my_list[0] == 1

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
