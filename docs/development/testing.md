# Testing

## Backend Testing

### Unit Tests
```bash
pytest tests/unit/
```

### Integration Tests
```bash
pytest tests/integration/
```

### E2E Tests
```bash
pytest tests/e2e/
```

### Coverage
```bash
pytest --cov=app tests/
```

## Frontend Testing

### Unit Tests
```bash
npm run test
```

### E2E Tests
```bash
npm run test:e2e
```

## Test Structure

```
tests/
├── unit/          # Unit tests
├── integration/   # Integration tests
└── e2e/           # End-to-end tests
```

## Writing Tests

- Use descriptive test names
- Test edge cases
- Mock external dependencies
- Keep tests fast and isolated

